from django import forms
from django.contrib.auth.forms import AuthenticationForm, PasswordChangeForm

from .models import Organizador


class LoginForm(AuthenticationForm):
    """Formulário de autenticação do organizador (e-mail + senha)."""

    username = forms.EmailField(
        label="E-mail",
        widget=forms.EmailInput(
            attrs={
                "class": "form-control form-control-lg",
                "placeholder": "seu.email@exemplo.com",
                "autocomplete": "email",
                "autofocus": True,
            }
        ),
    )
    password = forms.CharField(
        label="Senha",
        strip=False,
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control form-control-lg",
                "placeholder": "Digite sua senha",
                "autocomplete": "current-password",
            }
        ),
    )

    error_messages = {
        "invalid_login": "E-mail ou senha incorretos. Verifique os dados e tente novamente.",
        "inactive": "Esta conta está desativada.",
    }


class AtualizarNomeOrganizadorForm(forms.ModelForm):
    nome = forms.CharField(
        label="Nome completo",
        max_length=150,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "autocomplete": "name",
                "placeholder": "Seu nome completo",
            }
        ),
    )

    class Meta:
        model = Organizador
        fields = ("nome",)

    def clean_nome(self):
        return self.cleaned_data["nome"].strip()


class AlterarSenhaOrganizadorForm(PasswordChangeForm):
    def __init__(self, user, *args, **kwargs):
        super().__init__(user, *args, **kwargs)
        campos = (
            ("old_password", "Senha atual", "current-password"),
            ("new_password1", "Nova senha", "new-password"),
            ("new_password2", "Confirmar nova senha", "new-password"),
        )
        for nome, rotulo, autocomplete in campos:
            campo = self.fields[nome]
            campo.label = rotulo
            campo.widget.attrs.update(
                {"class": "form-control", "autocomplete": autocomplete}
            )
