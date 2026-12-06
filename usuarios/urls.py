from django.urls import path

from .views import CadastroOrganizadorView, ContaView, LoginView, LogoutView

urlpatterns = [
    path("login/", LoginView.as_view(), name="login"),
    path("cadastro/", CadastroOrganizadorView.as_view(), name="cadastro"),
    path("minha-conta/", ContaView.as_view(), name="conta"),
    path("logout/", LogoutView.as_view(), name="logout"),
]
