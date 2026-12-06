from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from usuarios.models import Organizador

from .models import Evento, Inscricao, Participante
from .services import (
    EventoIndisponivel,
    EventoNaoEncontrado,
    EventoService,
    InscricaoDuplicada,
    InscricaoService,
    RegraNegocioError,
)


class BaseEventosTestCase(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.organizador = Organizador.objects.create_user(
            email="organizador@teste.com",
            password="senha123",
            nome="Organizador Teste",
            is_staff=True,
        )

    def dados_evento(self, **alteracoes):
        agora = timezone.now()
        dados = {
            "titulo": "Caminhada de teste",
            "descricao": "Descrição da caminhada de teste.",
            "local": "Centro — Natal/RN",
            "ponto_encontro": "Praça central",
            "imagem": None,
            "data_hora": agora + timedelta(days=10),
            "data_fim_inscricao": agora + timedelta(days=8),
            "duracao_estimada": 120,
            "quantidade_maxima_vagas": 10,
        }
        dados.update(alteracoes)
        return dados

    def criar_evento(self, **alteracoes):
        return EventoService.get_instancia().cadastrar_evento(
            self.organizador, self.dados_evento(**alteracoes)
        )

    def dados_participante(self, **alteracoes):
        dados = {
            "nome": "Maria da Silva",
            "email": "maria@exemplo.com",
            "telefone": "(84) 99999-9999",
        }
        dados.update(alteracoes)
        return dados


class EventoServiceTests(BaseEventosTestCase):
    def test_cadastrar_evento_valido(self):
        evento = self.criar_evento()

        self.assertEqual(evento.organizador, self.organizador)
        self.assertEqual(evento.status, Evento.Status.ABERTO)
        self.assertEqual(evento.vagas_disponiveis, 10)
        self.assertTrue(evento.inscricoes_abertas)

    def test_nao_permite_evento_no_passado(self):
        with self.assertRaises(RegraNegocioError):
            self.criar_evento(
                data_hora=timezone.now() - timedelta(days=1),
                data_fim_inscricao=timezone.now() - timedelta(days=2),
            )

    def test_nao_permite_fim_das_inscricoes_apos_o_evento(self):
        agora = timezone.now()
        with self.assertRaises(RegraNegocioError):
            self.criar_evento(
                data_hora=agora + timedelta(days=5),
                data_fim_inscricao=agora + timedelta(days=6),
            )

    def test_listar_disponiveis_ignora_cancelados_e_realizados(self):
        disponivel = self.criar_evento(titulo="Disponível")
        cancelado = self.criar_evento(titulo="Cancelado")
        EventoService.get_instancia().cancelar_evento(cancelado.pk)

        Evento.objects.create(
            organizador=self.organizador,
            titulo="Evento passado",
            descricao="Já aconteceu.",
            local="Natal",
            data_hora=timezone.now() - timedelta(days=3),
            data_fim_inscricao=timezone.now() - timedelta(days=5),
            duracao_estimada=90,
            quantidade_maxima_vagas=10,
        )
        Evento.objects.create(
            organizador=self.organizador,
            titulo="Inscrições encerradas",
            descricao="O prazo terminou.",
            local="Natal",
            data_hora=timezone.now() + timedelta(days=3),
            data_fim_inscricao=timezone.now() - timedelta(days=1),
            duracao_estimada=90,
            quantidade_maxima_vagas=10,
        )

        eventos = list(EventoService.get_instancia().listar_eventos_disponiveis())

        self.assertEqual(eventos, [disponivel])

    def test_obter_evento_cancelado_nao_e_publico(self):
        evento = self.criar_evento()
        EventoService.get_instancia().cancelar_evento(evento.pk)

        with self.assertRaises(EventoIndisponivel):
            EventoService.get_instancia().obter_evento_publico(evento.pk)

    def test_obter_evento_inexistente(self):
        with self.assertRaises(EventoNaoEncontrado):
            EventoService.get_instancia().obter_evento(9999)

    def test_atualizar_evento(self):
        evento = self.criar_evento()

        atualizado = EventoService.get_instancia().atualizar_evento(
            evento.pk, self.dados_evento(titulo="Novo título")
        )

        self.assertEqual(atualizado.titulo, "Novo título")

    def test_nao_reduzir_vagas_abaixo_dos_inscritos(self):
        evento = self.criar_evento(quantidade_maxima_vagas=5)
        InscricaoService.get_instancia().realizar_inscricao(
            evento.pk, self.dados_participante()
        )

        with self.assertRaises(RegraNegocioError):
            EventoService.get_instancia().atualizar_evento(
                evento.pk, self.dados_evento(quantidade_maxima_vagas=0)
            )

    def test_estatisticas(self):
        evento = self.criar_evento()
        InscricaoService.get_instancia().realizar_inscricao(
            evento.pk, self.dados_participante()
        )

        estatisticas = EventoService.get_instancia().estatisticas()

        self.assertEqual(estatisticas["total_eventos"], 1)
        self.assertEqual(estatisticas["eventos_abertos"], 1)
        self.assertEqual(estatisticas["total_inscricoes"], 1)
        self.assertEqual(estatisticas["participantes_unicos"], 1)
        self.assertEqual(estatisticas["proximo_evento"], evento)


class InscricaoServiceTests(BaseEventosTestCase):
    def test_realizar_inscricao(self):
        evento = self.criar_evento()
        inscricao = InscricaoService.get_instancia().realizar_inscricao(
            evento.pk, self.dados_participante()
        )

        self.assertEqual(inscricao.situacao, Inscricao.Situacao.ATIVA)
        self.assertEqual(inscricao.participante.email, "maria@exemplo.com")
        self.assertEqual(Participante.objects.count(), 1)
        self.assertEqual(evento.vagas_disponiveis, 9)

    def test_normaliza_email_do_participante(self):
        evento = self.criar_evento()
        inscricao = InscricaoService.get_instancia().realizar_inscricao(
            evento.pk, self.dados_participante(email="  MARIA@Exemplo.COM ")
        )

        self.assertEqual(inscricao.participante.email, "maria@exemplo.com")

    def test_nao_permite_inscricao_duplicada(self):
        evento = self.criar_evento()
        servico = InscricaoService.get_instancia()
        servico.realizar_inscricao(evento.pk, self.dados_participante())

        with self.assertRaises(InscricaoDuplicada):
            servico.realizar_inscricao(evento.pk, self.dados_participante())

        self.assertEqual(Inscricao.objects.count(), 1)

    def test_evento_lotado(self):
        evento = self.criar_evento(quantidade_maxima_vagas=1)
        servico = InscricaoService.get_instancia()
        servico.realizar_inscricao(evento.pk, self.dados_participante())

        with self.assertRaises(RegraNegocioError):
            servico.realizar_inscricao(
                evento.pk,
                self.dados_participante(
                    nome="João Pereira", email="joao@exemplo.com"
                ),
            )

    def test_inscricao_em_evento_cancelado(self):
        evento = self.criar_evento()
        EventoService.get_instancia().cancelar_evento(evento.pk)

        with self.assertRaises(EventoIndisponivel):
            InscricaoService.get_instancia().realizar_inscricao(
                evento.pk, self.dados_participante()
            )

    def test_remover_inscricao_libera_vaga(self):
        evento = self.criar_evento(quantidade_maxima_vagas=1)
        servico = InscricaoService.get_instancia()
        inscricao = servico.realizar_inscricao(
            evento.pk, self.dados_participante()
        )

        servico.remover_inscricao(inscricao.pk)

        inscricao.refresh_from_db()
        evento.refresh_from_db()
        self.assertEqual(inscricao.situacao, Inscricao.Situacao.CANCELADA)
        self.assertEqual(evento.vagas_disponiveis, 1)
        self.assertEqual(servico.contar_inscritos(evento.pk), 0)

    def test_reinscricao_apos_remocao_reativa_registro(self):
        evento = self.criar_evento()
        servico = InscricaoService.get_instancia()
        inscricao = servico.realizar_inscricao(
            evento.pk, self.dados_participante()
        )
        servico.remover_inscricao(inscricao.pk)

        token_anterior = inscricao.token
        nova = servico.realizar_inscricao(evento.pk, self.dados_participante())

        self.assertEqual(nova.pk, inscricao.pk)
        self.assertEqual(nova.situacao, Inscricao.Situacao.ATIVA)
        self.assertNotEqual(nova.token, token_anterior)
        self.assertEqual(Inscricao.objects.count(), 1)

    def test_remover_inscricao_inexistente(self):
        with self.assertRaises(RegraNegocioError):
            InscricaoService.get_instancia().remover_inscricao(9999)

    def test_listar_inscricoes_com_busca(self):
        evento = self.criar_evento()
        servico = InscricaoService.get_instancia()
        servico.realizar_inscricao(evento.pk, self.dados_participante())
        servico.realizar_inscricao(
            evento.pk,
            self.dados_participante(
                nome="Carlos Andrade", email="carlos@exemplo.com"
            ),
        )

        resultado = servico.listar_inscricoes(busca="Carlos")

        self.assertEqual(resultado.count(), 1)
        self.assertEqual(resultado.first().participante.nome, "Carlos Andrade")


class EventosViewsTests(BaseEventosTestCase):
    def test_pagina_inicial(self):
        self.assertEqual(self.client.get(reverse("core:home")).status_code, 200)

    def test_lista_publica(self):
        self.criar_evento()
        resposta = self.client.get(reverse("eventos:lista"))
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "Caminhada de teste")

    def test_detalhe_publico(self):
        evento = self.criar_evento()
        resposta = self.client.get(
            reverse("eventos:detalhe", kwargs={"pk": evento.pk})
        )
        self.assertEqual(resposta.status_code, 200)

    def test_fluxo_de_inscricao(self):
        evento = self.criar_evento()

        resposta = self.client.post(
            reverse("eventos:inscricao", kwargs={"pk": evento.pk}),
            {
                "nome": "Maria da Silva",
                "email": "maria@exemplo.com",
                "telefone": "(84) 99999-9999",
            },
        )

        self.assertEqual(resposta.status_code, 302)
        inscricao = Inscricao.objects.get()
        self.assertRedirects(
            resposta,
            reverse(
                "eventos:inscricao_sucesso",
                kwargs={"token": str(inscricao.token)},
            ),
            fetch_redirect_response=False,
        )

    def test_comprovante_usa_token_privado(self):
        evento = self.criar_evento()
        inscricao = InscricaoService.get_instancia().realizar_inscricao(
            evento.pk, self.dados_participante()
        )

        resposta = self.client.get(
            reverse(
                "eventos:inscricao_sucesso",
                kwargs={"token": str(inscricao.token)},
            )
        )
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "Maria da Silva")

        invalido = self.client.get(
            reverse(
                "eventos:inscricao_sucesso",
                kwargs={"token": "00000000-0000-0000-0000-000000000000"},
            )
        )
        self.assertEqual(invalido.status_code, 302)

    def test_inscricao_duplicada_exibe_erro(self):
        evento = self.criar_evento()
        dados = {
            "nome": "Maria da Silva",
            "email": "maria@exemplo.com",
            "telefone": "(84) 99999-9999",
        }
        self.client.post(
            reverse("eventos:inscricao", kwargs={"pk": evento.pk}), dados
        )

        resposta = self.client.post(
            reverse("eventos:inscricao", kwargs={"pk": evento.pk}), dados
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "já está inscrito")

    def test_painel_exige_autenticacao(self):
        resposta = self.client.get(reverse("painel:dashboard"))
        self.assertEqual(resposta.status_code, 302)
        self.assertIn(reverse("login"), resposta.url)

    def test_painel_bloqueia_usuario_sem_permissao_administrativa(self):
        visitante = Organizador.objects.create_user(
            email="visitante@teste.com",
            password="senha123",
            nome="Visitante",
        )
        self.client.force_login(visitante)

        resposta = self.client.get(reverse("painel:dashboard"))

        self.assertEqual(resposta.status_code, 403)

    def test_login_rejeita_usuario_sem_permissao_administrativa(self):
        Organizador.objects.create_user(
            email="visitante@teste.com",
            password="senha123",
            nome="Visitante",
        )

        resposta = self.client.post(
            reverse("login"),
            {
                "username": "visitante@teste.com",
                "password": "senha123",
            },
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "não possui permissão")
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_login_do_organizador(self):
        resposta = self.client.post(
            reverse("login"),
            {
                "username": "organizador@teste.com",
                "password": "senha123",
            },
        )
        self.assertRedirects(
            resposta, reverse("painel:dashboard"), fetch_redirect_response=False
        )

    def test_login_respeita_proximo_destino_seguro(self):
        resposta = self.client.post(
            reverse("login") + "?next=/painel/eventos/",
            {
                "username": "organizador@teste.com",
                "password": "senha123",
                "next": "/painel/eventos/",
            },
        )

        self.assertRedirects(
            resposta, reverse("painel:eventos"), fetch_redirect_response=False
        )

    def test_login_ignora_destino_externo(self):
        resposta = self.client.post(
            reverse("login"),
            {
                "username": "organizador@teste.com",
                "password": "senha123",
                "next": "https://exemplo-malicioso.com/",
            },
        )

        self.assertRedirects(
            resposta, reverse("painel:dashboard"), fetch_redirect_response=False
        )

    def test_painel_lista_eventos_autenticado(self):
        self.client.force_login(self.organizador)
        resposta = self.client.get(reverse("painel:eventos"))
        self.assertEqual(resposta.status_code, 200)

    def test_painel_cadastra_evento(self):
        self.client.force_login(self.organizador)
        agora = timezone.now()

        resposta = self.client.post(
            reverse("painel:evento_novo"),
            {
                "titulo": "Evento pelo painel",
                "descricao": "Descrição criada pelo painel.",
                "local": "Natal/RN",
                "ponto_encontro": "Praça central",
                "data_hora": (agora + timedelta(days=20)).strftime(
                    "%Y-%m-%dT%H:%M"
                ),
                "data_fim_inscricao": (agora + timedelta(days=18)).strftime(
                    "%Y-%m-%dT%H:%M"
                ),
                "duracao_estimada": 90,
                "quantidade_maxima_vagas": 15,
            },
        )

        self.assertRedirects(
            resposta, reverse("painel:eventos"), fetch_redirect_response=False
        )
        self.assertTrue(Evento.objects.filter(titulo="Evento pelo painel").exists())

    def test_modal_exibe_campos_do_evento_sem_campo_de_acessibilidade_extra(self):
        self.client.force_login(self.organizador)

        resposta = self.client.get(reverse("core:home"))

        self.assertContains(resposta, 'name="data_fim_inscricao"')
        self.assertContains(resposta, 'name="duracao_estimada"')
        self.assertContains(resposta, 'name="imagem"')
        self.assertNotContains(resposta, 'name="notas_acessibilidade"')

    def test_modal_cadastra_evento_e_retorna_a_pagina_inicial(self):
        self.client.force_login(self.organizador)
        agora = timezone.now()
        dados = self.dados_evento()

        resposta = self.client.post(
            reverse("painel:evento_novo"),
            {
                "origem": "modal-inicio",
                "titulo": dados["titulo"],
                "descricao": dados["descricao"],
                "local": dados["local"],
                "ponto_encontro": dados["ponto_encontro"],
                "data_hora": (agora + timedelta(days=20)).strftime(
                    "%Y-%m-%dT%H:%M"
                ),
                "data_fim_inscricao": (agora + timedelta(days=18)).strftime(
                    "%Y-%m-%dT%H:%M"
                ),
                "duracao_estimada": dados["duracao_estimada"],
                "quantidade_maxima_vagas": dados["quantidade_maxima_vagas"],
            },
        )

        self.assertRedirects(
            resposta, reverse("core:home"), fetch_redirect_response=False
        )
        self.assertEqual(Evento.objects.get().organizador, self.organizador)

    def test_modal_reabre_com_erro_de_regra_de_negocio(self):
        self.client.force_login(self.organizador)
        agora = timezone.now()

        resposta = self.client.post(
            reverse("painel:evento_novo"),
            {
                "origem": "modal-inicio",
                "titulo": "Caminhada fora do prazo",
                "descricao": "Descrição de teste.",
                "local": "Natal/RN",
                "ponto_encontro": "Praça central",
                "data_hora": (agora + timedelta(days=10)).strftime(
                    "%Y-%m-%dT%H:%M"
                ),
                "data_fim_inscricao": (agora + timedelta(days=11)).strftime(
                    "%Y-%m-%dT%H:%M"
                ),
                "duracao_estimada": 90,
                "quantidade_maxima_vagas": 10,
            },
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertTrue(resposta.context["abrir_modal_evento"])
        self.assertContains(resposta, "O prazo de inscrição deve terminar antes")
        self.assertEqual(Evento.objects.count(), 0)
