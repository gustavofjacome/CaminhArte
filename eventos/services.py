"""Camada de aplicação (Services) do app de eventos.

As views nunca acessam o ORM diretamente: toda regra de negócio e consulta
passa por estas classes, conforme a orientação do projeto.
"""

import uuid

from django.db import transaction
from django.db.models import Count, Q
from django.utils import timezone

from .models import Evento, Inscricao, Participante


# ---------------------------------------------------------------------------
# Exceções de domínio
# ---------------------------------------------------------------------------
class RegraNegocioError(Exception):
    """Erro de regra de negócio que pode ser apresentado ao usuário."""


class EventoNaoEncontrado(RegraNegocioError):
    pass


class EventoIndisponivel(RegraNegocioError):
    pass


class InscricaoNaoEncontrada(RegraNegocioError):
    pass


class InscricaoDuplicada(RegraNegocioError):
    pass


class EventoSemVagas(RegraNegocioError):
    pass


class InscricoesEncerradas(RegraNegocioError):
    pass


class EventoService:
    """Regras de negócio dos eventos do CaminArte."""

    _instancia = None

    @classmethod
    def get_instancia(cls):
        if cls._instancia is None:
            cls._instancia = cls()
        return cls._instancia

    # --------------------------------------------------------------- consulta
    def _queryset_base(self):
        return Evento.objects.select_related("organizador").annotate(
            qtd_inscritos_ativos=Count(
                "inscricoes",
                filter=Q(inscricoes__situacao=Inscricao.Situacao.ATIVA),
                distinct=True,
            )
        )

    def listar_eventos_disponiveis(self, limite=None):
        """CDU-001 • Eventos abertos, futuros e com inscrições em prazo."""
        agora = timezone.now()
        queryset = (
            self._queryset_base()
            .filter(
                status=Evento.Status.ABERTO,
                data_hora__gte=agora,
                data_fim_inscricao__gte=agora,
            )
            .order_by("data_hora")
        )
        return queryset[:limite] if limite else queryset

    def listar_eventos_cadastrados(self, busca=None):
        """CDU-006 • Todos os eventos cadastrados, para o organizador."""
        queryset = self._queryset_base().order_by("-data_hora")

        if busca:
            termo = busca.strip()
            queryset = queryset.filter(
                Q(titulo__icontains=termo)
                | Q(local__icontains=termo)
                | Q(ponto_encontro__icontains=termo)
            )
        return queryset

    def obter_evento(self, evento_id):
        """Busca um evento para a área administrativa."""
        try:
            return self._queryset_base().get(pk=evento_id)
        except Evento.DoesNotExist as erro:
            raise EventoNaoEncontrado("Evento não encontrado.") from erro

    def obter_evento_publico(self, evento_id):
        """CDU-002 • Busca um evento visível para o participante."""
        try:
            evento = self._queryset_base().get(pk=evento_id)
        except Evento.DoesNotExist as erro:
            raise EventoNaoEncontrado("Evento não encontrado.") from erro

        if evento.status == Evento.Status.CANCELADO:
            raise EventoIndisponivel("Este evento foi cancelado e não está disponível.")

        return evento

    def contar_inscritos(self, evento_id):
        """CDU-010 • Quantidade de inscrições válidas de um evento."""
        return Inscricao.objects.filter(
            evento_id=evento_id, situacao=Inscricao.Situacao.ATIVA
        ).count()

    # --------------------------------------------------------------- cadastro
    @staticmethod
    def _campos_do_evento():
        return (
            "titulo",
            "descricao",
            "local",
            "ponto_encontro",
            "imagem",
            "data_hora",
            "data_fim_inscricao",
            "duracao_estimada",
            "quantidade_maxima_vagas",
        )

    def _validar_evento(self, dados, evento=None):
        agora = timezone.now()
        data_hora = dados.get("data_hora")
        fim_inscricao = dados.get("data_fim_inscricao")
        vagas = dados.get("quantidade_maxima_vagas")
        duracao = dados.get("duracao_estimada")

        for campo, rotulo in (
            ("titulo", "título"),
            ("descricao", "descrição"),
            ("local", "local"),
        ):
            if not str(dados.get(campo) or "").strip():
                raise RegraNegocioError(f"Informe o {rotulo} do evento.")

        if not data_hora or not fim_inscricao:
            raise RegraNegocioError("Informe a data do evento e o prazo de inscrição.")

        if data_hora <= agora:
            raise RegraNegocioError("A data e o horário do evento devem ser futuros.")

        if evento is None and fim_inscricao <= agora:
            raise RegraNegocioError(
                "O prazo final de inscrição deve ser uma data futura."
            )

        if fim_inscricao >= data_hora:
            raise RegraNegocioError(
                "O prazo de inscrição deve terminar antes do início do evento."
            )

        if not vagas or vagas < 1:
            raise RegraNegocioError("O evento precisa ter pelo menos uma vaga.")

        if duracao is not None and duracao < 1:
            raise RegraNegocioError("A duração estimada deve ser maior que zero.")

        if evento and vagas < evento.inscritos_ativos:
            raise RegraNegocioError(
                f"O evento já possui {evento.inscritos_ativos} inscritos. "
                "A quantidade de vagas não pode ser menor que esse total."
            )

    def cadastrar_evento(self, organizador, dados):
        """CDU-005 • Cadastra um novo evento após validar as regras."""
        self._validar_evento(dados)
        campos = {campo: dados.get(campo) for campo in self._campos_do_evento()}
        return Evento.objects.create(organizador=organizador, **campos)

    def atualizar_evento(self, evento_id, dados):
        """CDU-007 • Atualiza um evento existente."""
        evento = self.obter_evento(evento_id)
        self._validar_evento(dados, evento=evento)

        for campo in self._campos_do_evento():
            setattr(evento, campo, dados.get(campo))

        evento.save()
        return evento

    def cancelar_evento(self, evento_id):
        """CDU-008 • Cancela o evento e impede novas inscrições."""
        evento = self.obter_evento(evento_id)

        if evento.status != Evento.Status.CANCELADO:
            evento.status = Evento.Status.CANCELADO
            evento.save(update_fields=["status", "atualizado_em"])

        return evento

    # ------------------------------------------------------------ estatísticas
    def estatisticas(self):
        agora = timezone.now()
        inscricoes_ativas = Inscricao.objects.filter(
            situacao=Inscricao.Situacao.ATIVA
        )
        proximo_evento = (
            self._queryset_base()
            .filter(status=Evento.Status.ABERTO, data_hora__gte=agora)
            .order_by("data_hora")
            .first()
        )

        return {
            "total_eventos": Evento.objects.count(),
            "eventos_abertos": Evento.objects.filter(
                status=Evento.Status.ABERTO, data_hora__gte=agora
            ).count(),
            "eventos_realizados": Evento.objects.filter(
                status=Evento.Status.ABERTO, data_hora__lt=agora
            ).count(),
            "total_inscricoes": inscricoes_ativas.count(),
            "participantes_unicos": Participante.objects.filter(
                inscricoes__situacao=Inscricao.Situacao.ATIVA
            )
            .distinct()
            .count(),
            "proximo_evento": proximo_evento,
        }


class InscricaoService:
    """Regras de negócio das inscrições nos eventos."""

    _instancia = None

    @classmethod
    def get_instancia(cls):
        if cls._instancia is None:
            cls._instancia = cls()
        return cls._instancia

    # --------------------------------------------------------------- consulta
    def listar_inscricoes(self, busca=None, evento_id=None):
        """CDU-009 / CDU-011 • Lista inscrições válidas."""
        queryset = Inscricao.objects.filter(
            situacao=Inscricao.Situacao.ATIVA
        ).select_related("participante", "evento")

        if evento_id is not None:
            queryset = queryset.filter(evento_id=evento_id)

        if busca:
            termo = busca.strip()
            queryset = queryset.filter(
                Q(participante__nome__icontains=termo)
                | Q(participante__email__icontains=termo)
                | Q(participante__telefone__icontains=termo)
                | Q(evento__titulo__icontains=termo)
            )

        return queryset.order_by("-data_inscricao")

    def listar_inscricoes_do_evento(self, evento_id):
        """CDU-009 • Participantes inscritos em um evento."""
        return self.listar_inscricoes(evento_id=evento_id)

    def obter_inscricao(self, inscricao_id):
        try:
            return Inscricao.objects.select_related("participante", "evento").get(
                pk=inscricao_id, situacao=Inscricao.Situacao.ATIVA
            )
        except Inscricao.DoesNotExist as erro:
            raise InscricaoNaoEncontrada("Inscrição não encontrada.") from erro

    def obter_inscricao_por_token(self, token):
        """Acesso ao comprovante por token, evitando exposição de IDs."""
        try:
            return Inscricao.objects.select_related("participante", "evento").get(
                token=token, situacao=Inscricao.Situacao.ATIVA
            )
        except Inscricao.DoesNotExist as erro:
            raise InscricaoNaoEncontrada("Inscrição não encontrada.") from erro

    def contar_inscritos(self, evento_id):
        """CDU-010 • Quantidade de inscritos válidos."""
        return Inscricao.objects.filter(
            evento_id=evento_id, situacao=Inscricao.Situacao.ATIVA
        ).count()

    # --------------------------------------------------------------- inscrição
    def realizar_inscricao(self, evento_id, dados):
        """CDU-003 • Registra a inscrição com todas as validações."""
        nome = (dados.get("nome") or "").strip()
        email = (dados.get("email") or "").strip().lower()
        telefone = (dados.get("telefone") or "").strip()

        if not nome or not email:
            raise RegraNegocioError("Informe o nome e o e-mail do participante.")

        with transaction.atomic():
            try:
                evento = Evento.objects.select_for_update().get(pk=evento_id)
            except Evento.DoesNotExist as erro:
                raise EventoNaoEncontrado("Evento não encontrado.") from erro

            if evento.status == Evento.Status.CANCELADO:
                raise EventoIndisponivel("Este evento foi cancelado.")

            agora = timezone.now()

            if agora > evento.data_fim_inscricao:
                raise InscricoesEncerradas(
                    "O prazo de inscrição para este evento foi encerrado."
                )

            if agora >= evento.data_hora:
                raise InscricoesEncerradas("Este evento já foi iniciado.")

            if evento.vagas_disponiveis <= 0:
                raise EventoSemVagas(
                    "O evento está lotado. Todas as vagas já foram preenchidas."
                )

            participante, criado = Participante.objects.get_or_create(
                email=email,
                defaults={"nome": nome, "telefone": telefone},
            )

            if not criado:
                alteracoes = []
                if nome and participante.nome != nome:
                    participante.nome = nome
                    alteracoes.append("nome")
                if telefone and participante.telefone != telefone:
                    participante.telefone = telefone
                    alteracoes.append("telefone")
                if alteracoes:
                    participante.save(update_fields=alteracoes)

            inscricao_existente = Inscricao.objects.filter(
                evento=evento, participante=participante
            ).first()

            if inscricao_existente:
                if inscricao_existente.situacao == Inscricao.Situacao.ATIVA:
                    raise InscricaoDuplicada(
                        "Você já está inscrito(a) neste evento. "
                        "Não é possível realizar outra inscrição."
                    )

                # Reaproveita o registro cancelado, reativando a inscrição.
                # Um novo token invalida o comprovante antigo e a data passa a
                # refletir a inscrição atual.
                inscricao_existente.situacao = Inscricao.Situacao.ATIVA
                inscricao_existente.data_inscricao = timezone.now()
                inscricao_existente.token = uuid.uuid4()
                inscricao_existente.save(
                    update_fields=["situacao", "data_inscricao", "token"]
                )
                return inscricao_existente

            return Inscricao.objects.create(
                evento=evento, participante=participante
            )

    # ---------------------------------------------------------------- remoção
    def remover_inscricao(self, inscricao_id):
        """CDU-012 • Remove logicamente a inscrição e libera a vaga."""
        with transaction.atomic():
            try:
                inscricao = Inscricao.objects.select_for_update().select_related(
                    "evento", "participante"
                ).get(pk=inscricao_id)
            except Inscricao.DoesNotExist as erro:
                raise InscricaoNaoEncontrada("Inscrição não encontrada.") from erro

            if inscricao.situacao != Inscricao.Situacao.ATIVA:
                raise InscricaoNaoEncontrada("Esta inscrição já foi removida.")

            inscricao.situacao = Inscricao.Situacao.CANCELADA
            inscricao.save(update_fields=["situacao"])
            return inscricao
