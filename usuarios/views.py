from django.contrib import messages
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views import View

from .forms import LoginForm
from .services import CredenciaisInvalidas, UsuarioService


class LoginView(View):
    """CDU-004 • Realizar login do organizador."""

    template_name = "painel/login.html"

    def _destino(self, request):
        """Retorna o próximo destino seguro informado na requisição."""
        destino = request.POST.get("next") or request.GET.get("next") or ""
        if destino and url_has_allowed_host_and_scheme(
            destino,
            allowed_hosts={request.get_host()},
            require_https=request.is_secure(),
        ):
            return destino
        return None

    def get(self, request):
        if request.user.is_authenticated:
            return redirect("painel:dashboard")

        return render(
            request,
            self.template_name,
            {"form": LoginForm(request), "next": request.GET.get("next", "")},
        )

    def post(self, request):
        form = LoginForm(request, data=request.POST)
        destino = self._destino(request)

        if form.is_valid():
            servico = UsuarioService.get_instancia()
            try:
                servico.autenticar(
                    request,
                    form.cleaned_data["username"],
                    form.cleaned_data["password"],
                )
            except CredenciaisInvalidas as erro:
                form.add_error(None, str(erro))
            else:
                messages.success(request, "Bem-vindo(a) de volta ao CaminArte!")
                return redirect(destino or "painel:dashboard")
        elif not form.non_field_errors():
            messages.error(request, "Preencha o e-mail e a senha para continuar.")

        return render(
            request,
            self.template_name,
            {"form": form, "next": request.POST.get("next", "")},
        )


class LogoutView(View):
    """Encerra a sessão do organizador."""

    http_method_names = ["post"]

    def post(self, request):
        UsuarioService.get_instancia().sair(request)
        messages.info(request, "Sessão encerrada com sucesso.")
        return redirect("core:home")
