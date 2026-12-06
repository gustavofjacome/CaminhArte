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


class CadastroOrganizadorForm(forms.Form):
    """Cadastro público usando apenas os dados do organizador."""

    nome = forms.CharField(
        label="Nome completo",
        max_length=150,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Seu nome completo",
                "autocomplete": "name",
            }
        ),
    )
    email = forms.EmailField(
        label="E-mail",
        widget=forms.EmailInput(
            attrs={
                "class": "form-control",
                "placeholder": "seu.email@exemplo.com",
                "autocomplete": "email",
            }
        ),
    )
    senha = forms.CharField(
        label="Senha",
        min_length=6,
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control",
                "placeholder": "Mínimo de 6 caracteres",
                "autocomplete": "new-password",
            }
        ),
    )
    confirmar_senha = forms.CharField(
        label="Confirmar senha",
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control",
                "placeholder": "Repita sua senha",
                "autocomplete": "new-password",
            }
        ),
    )

    def clean_nome(self):
        return self.cleaned_data["nome"].strip()

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if Organizador.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "Já existe um organizador cadastrado com este e-mail."
            )
        return email

    def clean(self):
        dados = super().clean()
        senha = dados.get("senha")
        confirmar_senha = dados.get("confirmar_senha")
        if senha and confirmar_senha and senha != confirmar_senha:
            self.add_error("confirmar_senha", "As senhas não coincidem.")
        return dados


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
