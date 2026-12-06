from django.views import View
from django.shortcuts import render

from eventos.forms import EventoForm
from eventos.services import EventoService


class HomeView(View):
    """Página inicial do CaminArte (pública)."""

    template_name = "core/home.html"

    def get(self, request):
        servico = EventoService.get_instancia()
        return render(
            request,
            self.template_name,
            {
                "eventos_destaque": servico.listar_eventos_disponiveis(limite=3),
                "estatisticas": servico.estatisticas(),
                "form_evento": EventoForm(),
            },
        )
