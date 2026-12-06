from django.urls import path

from .views import ContaView, LoginView, LogoutView

urlpatterns = [
    path("login/", LoginView.as_view(), name="login"),
    path("minha-conta/", ContaView.as_view(), name="conta"),
    path("logout/", LogoutView.as_view(), name="logout"),
]
