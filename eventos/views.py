from django.contrib import messages
from django.shortcuts import redirect, render
from django.views import View

from usuarios.mixins import AdminRequiredMixin

from .forms import EventoForm, InscricaoForm
from .services import (
    EventoIndisponivel,
    EventoNaoEncontrado,
    EventoService,
    InscricaoNaoEncontrada,
    InscricaoService,
    RegraNegocioError,
)


# ---------------------------------------------------------------------------
# Área pública • Participante
# ---------------------------------------------------------------------------
class EventoListView(View):
    """CDU-001 • Lista os eventos disponíveis para inscrição."""

    template_name = "eventos/lista.html"

    def get(self, request):
        servico = EventoService.get_instancia()
        eventos = servico.listar_eventos_disponiveis()
        return render(
            request,
            self.template_name,
            {
                "eventos": eventos,
                "total_eventos": len(eventos),
            },
        )


class EventoDetalheView(View):
    """CDU-002 • Exibe os detalhes de um evento."""

    template_name = "eventos/detalhe.html"

    def get(self, request, pk):
        servico = EventoService.get_instancia()
        try:
            evento = servico.obter_evento_publico(pk)
        except (EventoNaoEncontrado, EventoIndisponivel) as erro:
            return render(
                request,
                "eventos/indisponivel.html",
                {"mensagem": str(erro)},
                status=404,
            )

        return render(request, self.template_name, {"evento": evento})


class InscricaoCreateView(View):
    """CDU-003 • Formulário e registro de inscrição."""

    template_name = "eventos/inscricao_form.html"

    def _evento(self, pk):
        return EventoService.get_instancia().obter_evento_publico(pk)

    def get(self, request, pk):
        try:
            evento = self._evento(pk)
        except (EventoNaoEncontrado, EventoIndisponivel) as erro:
            return render(
                request,
                "eventos/indisponivel.html",
                {"mensagem": str(erro)},
                status=404,
            )

        if not evento.inscricoes_abertas:
            messages.warning(
                request,
                "As inscrições para este evento não estão disponíveis no momento.",
            )
            return redirect("eventos:detalhe", pk=evento.pk)

        return render(
            request,
            self.template_name,
            {"evento": evento, "form": InscricaoForm()},
        )

    def post(self, request, pk):
        try:
            evento = self._evento(pk)
        except (EventoNaoEncontrado, EventoIndisponivel) as erro:
            return render(
                request,
                "eventos/indisponivel.html",
                {"mensagem": str(erro)},
                status=404,
            )

        form = InscricaoForm(request.POST)

        if not form.is_valid():
            messages.error(request, "Revise os campos destacados para continuar.")
            return render(
                request,
                self.template_name,
                {"evento": evento, "form": form},
            )

        servico = InscricaoService.get_instancia()
        try:
            inscricao = servico.realizar_inscricao(evento.pk, form.cleaned_data)
        except RegraNegocioError as erro:
            form.add_error(None, str(erro))
            return render(
                request,
                self.template_name,
                {"evento": evento, "form": form},
            )

        messages.success(request, "Inscrição realizada com sucesso!")
        return redirect(
            "eventos:inscricao_sucesso", token=str(inscricao.token)
        )


class InscricaoSucessoView(View):
    """Confirmação visual da inscrição, acessada por token privado."""

    template_name = "eventos/inscricao_sucesso.html"

    def get(self, request, token):
        servico = InscricaoService.get_instancia()
        try:
            inscricao = servico.obter_inscricao_por_token(token)
        except InscricaoNaoEncontrada:
            messages.error(request, "Não encontramos a inscrição informada.")
            return redirect("eventos:lista")

        return render(request, self.template_name, {"inscricao": inscricao})


# ---------------------------------------------------------------------------
# Área administrativa • Organizador
# ---------------------------------------------------------------------------
class PainelMixin(AdminRequiredMixin):
    """Restringe a gestão de eventos aos administradores do CaminArte."""


class DashboardView(PainelMixin, View):
    """Painel inicial com indicadores e atalhos."""

    template_name = "painel/dashboard.html"

    def get(self, request):
        evento_service = EventoService.get_instancia()
        inscricao_service = InscricaoService.get_instancia()

        return render(
            request,
            self.template_name,
            {
                "estatisticas": evento_service.estatisticas(),
                "ultimos_eventos": evento_service.listar_eventos_cadastrados()[:5],
                "ultimas_inscricoes": inscricao_service.listar_inscricoes()[:6],
            },
        )


class PainelEventoListView(PainelMixin, View):
    """CDU-006 • Consulta dos eventos cadastrados."""

    template_name = "painel/eventos_lista.html"

    def get(self, request):
        busca = request.GET.get("q", "").strip()
        servico = EventoService.get_instancia()
        eventos = servico.listar_eventos_cadastrados(busca=busca)
        return render(
            request,
            self.template_name,
            {"eventos": eventos, "busca": busca},
        )


class EventoCreateView(PainelMixin, View):
    """CDU-005 • Cadastro de evento."""

    template_name = "painel/evento_form.html"

    def get(self, request):
        return render(
            request,
            self.template_name,
            {"form": EventoForm(), "modo": "cadastrar"},
        )

    def post(self, request):
        form = EventoForm(request.POST, request.FILES)
        origem_modal = request.POST.get("origem") == "modal-inicio"

        if form.is_valid():
            servico = EventoService.get_instancia()
            try:
                evento = servico.cadastrar_evento(request.user, form.cleaned_data)
            except RegraNegocioError as erro:
                form.add_error(None, str(erro))
            else:
                messages.success(
                    request, f'Evento "{evento.titulo}" cadastrado com sucesso!'
                )
                if origem_modal:
                    return redirect("core:home")
                return redirect("painel:eventos")
        else:
            messages.error(request, "Revise os campos destacados para continuar.")

        if origem_modal:
            servico = EventoService.get_instancia()
            return render(
                request,
                "core/home.html",
                {
                    "eventos_destaque": servico.listar_eventos_disponiveis(limite=3),
                    "estatisticas": servico.estatisticas(),
                    "form_evento": form,
                    "abrir_modal_evento": True,
                },
            )

        return render(
            request,
            self.template_name,
            {"form": form, "modo": "cadastrar"},
        )


class EventoUpdateView(PainelMixin, View):
    """CDU-007 • Edição de evento."""

    template_name = "painel/evento_form.html"

    def _evento(self, pk):
        return EventoService.get_instancia().obter_evento(pk)

    def get(self, request, pk):
        try:
            evento = self._evento(pk)
        except EventoNaoEncontrado as erro:
            messages.error(request, str(erro))
            return redirect("painel:eventos")

        return render(
            request,
            self.template_name,
            {"form": EventoForm(instance=evento), "evento": evento, "modo": "editar"},
        )

    def post(self, request, pk):
        try:
            evento = self._evento(pk)
        except EventoNaoEncontrado as erro:
            messages.error(request, str(erro))
            return redirect("painel:eventos")

        form = EventoForm(request.POST, request.FILES, instance=evento)

        if form.is_valid():
            servico = EventoService.get_instancia()
            try:
                evento = servico.atualizar_evento(pk, form.cleaned_data)
            except RegraNegocioError as erro:
                form.add_error(None, str(erro))
            else:
                messages.success(
                    request, f'Evento "{evento.titulo}" atualizado com sucesso!'
                )
                return redirect("painel:eventos")
        else:
            messages.error(request, "Revise os campos destacados para continuar.")

        return render(
            request,
            self.template_name,
            {"form": form, "evento": evento, "modo": "editar"},
        )


class EventoCancelarView(PainelMixin, View):
    """CDU-008 • Cancelamento de evento com confirmação."""

    template_name = "painel/evento_cancelar.html"

    def _evento(self, pk):
        return EventoService.get_instancia().obter_evento(pk)

    def get(self, request, pk):
        try:
            evento = self._evento(pk)
        except EventoNaoEncontrado as erro:
            messages.error(request, str(erro))
            return redirect("painel:eventos")

        return render(request, self.template_name, {"evento": evento})

    def post(self, request, pk):
        servico = EventoService.get_instancia()
        try:
            evento = servico.cancelar_evento(pk)
        except EventoNaoEncontrado as erro:
            messages.error(request, str(erro))
        else:
            messages.success(request, f'Evento "{evento.titulo}" cancelado.')
        return redirect("painel:eventos")


class EventoParticipantesView(PainelMixin, View):
    """CDU-009 e CDU-010 • Participantes e quantidade de inscritos."""

    template_name = "painel/participantes.html"

    def get(self, request, pk):
        evento_service = EventoService.get_instancia()
        inscricao_service = InscricaoService.get_instancia()

        try:
            evento = evento_service.obter_evento(pk)
        except EventoNaoEncontrado as erro:
            messages.error(request, str(erro))
            return redirect("painel:eventos")

        inscricoes = inscricao_service.listar_inscricoes_do_evento(pk)

        return render(
            request,
            self.template_name,
            {
                "evento": evento,
                "inscricoes": inscricoes,
                "total_inscritos": inscricao_service.contar_inscritos(pk),
            },
        )


class PainelInscricoesView(PainelMixin, View):
    """CDU-011 • Consulta geral das inscrições."""

    template_name = "painel/inscricoes_lista.html"

    def get(self, request):
        busca = request.GET.get("q", "").strip()
        servico = InscricaoService.get_instancia()
        inscricoes = servico.listar_inscricoes(busca=busca)
        return render(
            request,
            self.template_name,
            {"inscricoes": inscricoes, "busca": busca, "total": inscricoes.count()},
        )


class InscricaoRemoverView(PainelMixin, View):
    """CDU-012 • Remoção de inscrição com confirmação."""

    template_name = "painel/inscricao_remover.html"

    def _inscricao(self, pk):
        return InscricaoService.get_instancia().obter_inscricao(pk)

    def get(self, request, pk):
        try:
            inscricao = self._inscricao(pk)
        except InscricaoNaoEncontrada as erro:
            messages.error(request, str(erro))
            return redirect("painel:inscricoes")

        return render(request, self.template_name, {"inscricao": inscricao})

    def post(self, request, pk):
        servico = InscricaoService.get_instancia()
        try:
            inscricao = servico.remover_inscricao(pk)
        except InscricaoNaoEncontrada as erro:
            messages.error(request, str(erro))
            return redirect("painel:inscricoes")

        messages.success(
            request,
            f'Inscrição de {inscricao.participante.nome} removida com sucesso.',
        )
        return redirect("painel:evento_participantes", pk=inscricao.evento_id)
