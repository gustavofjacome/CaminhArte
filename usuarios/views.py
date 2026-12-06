from django.contrib import messages
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponseBadRequest
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views import View

from .forms import (
    AlterarSenhaOrganizadorForm,
    AtualizarNomeOrganizadorForm,
    CadastroOrganizadorForm,
    LoginForm,
)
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


class CadastroOrganizadorView(View):
    template_name = "painel/cadastro.html"

    def get(self, request):
        if request.user.is_authenticated:
            return redirect("painel:dashboard")
        return render(
            request,
            self.template_name,
            {"form": CadastroOrganizadorForm()},
        )

    def post(self, request):
        if request.user.is_authenticated:
            return redirect("painel:dashboard")

        form = CadastroOrganizadorForm(request.POST)
        if form.is_valid():
            try:
                UsuarioService.get_instancia().registrar_organizador(
                    form.cleaned_data["email"],
                    form.cleaned_data["senha"],
                    form.cleaned_data["nome"],
                )
            except ValueError as erro:
                form.add_error(None, str(erro))
            else:
                messages.success(
                    request,
                    "Conta criada com sucesso. Entre para acessar a área do organizador.",
                )
                return redirect("login")

        return render(request, self.template_name, {"form": form})


class ContaView(LoginRequiredMixin, View):
    template_name = "painel/conta.html"

    def get(self, request):
        return self._render(request)

    def post(self, request):
        acao = request.POST.get("acao")
        if acao == "nome":
            nome_form = AtualizarNomeOrganizadorForm(
                request.POST, instance=request.user
            )
            if nome_form.is_valid():
                nome_form.save()
                messages.success(request, "Seu nome foi atualizado.")
                return redirect("conta")
            return self._render(request, nome_form=nome_form)

        if acao == "senha":
            senha_form = AlterarSenhaOrganizadorForm(request.user, request.POST)
            if senha_form.is_valid():
                usuario = senha_form.save()
                update_session_auth_hash(request, usuario)
                messages.success(request, "Sua senha foi alterada.")
                return redirect("conta")
            return self._render(request, senha_form=senha_form)

        return HttpResponseBadRequest("Ação inválida.")

    def _render(self, request, nome_form=None, senha_form=None):
        return render(
            request,
            self.template_name,
            {
                "nome_form": nome_form or AtualizarNomeOrganizadorForm(
                    instance=request.user
                ),
                "senha_form": senha_form or AlterarSenhaOrganizadorForm(
                    request.user
                ),
            },
        )
