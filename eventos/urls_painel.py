from django.urls import path

from .views import (
    DashboardView,
    EventoCancelarView,
    EventoCreateView,
    EventoParticipantesView,
    EventoUpdateView,
    InscricaoRemoverView,
    PainelEventoListView,
    PainelInscricoesView,
)

app_name = "painel"

urlpatterns = [
    path("", DashboardView.as_view(), name="dashboard"),
    path("eventos/", PainelEventoListView.as_view(), name="eventos"),
    path("eventos/novo/", EventoCreateView.as_view(), name="evento_novo"),
    path(
        "eventos/<int:pk>/editar/",
        EventoUpdateView.as_view(),
        name="evento_editar",
    ),
    path(
        "eventos/<int:pk>/cancelar/",
        EventoCancelarView.as_view(),
        name="evento_cancelar",
    ),
    path(
        "eventos/<int:pk>/participantes/",
        EventoParticipantesView.as_view(),
        name="evento_participantes",
    ),
    path("inscricoes/", PainelInscricoesView.as_view(), name="inscricoes"),
    path(
        "inscricoes/<int:pk>/remover/",
        InscricaoRemoverView.as_view(),
        name="inscricao_remover",
    ),
]
