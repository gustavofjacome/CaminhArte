from django.urls import path

from .views import (
    EventoDetalheView,
    EventoListView,
    InscricaoCreateView,
    InscricaoSucessoView,
)

app_name = "eventos"

urlpatterns = [
    path("", EventoListView.as_view(), name="lista"),
    path("<int:pk>/", EventoDetalheView.as_view(), name="detalhe"),
    path("<int:pk>/inscrever/", InscricaoCreateView.as_view(), name="inscricao"),
    path(
        "inscricao/<uuid:token>/sucesso/",
        InscricaoSucessoView.as_view(),
        name="inscricao_sucesso",
    ),
]
