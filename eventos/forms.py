from django import forms

from .models import Evento

INPUT_DATA_HORA = "%Y-%m-%dT%H:%M"


class EventoForm(forms.ModelForm):
    """Formulário de cadastro/edição de eventos (entrada de dados)."""

    class Meta:
        model = Evento
        fields = (
            "titulo",
            "descricao",
            "local",
            "ponto_encontro",
            "imagem",
            "data_hora",
            "data_fim_inscricao",
            "duracao_estimada",
            "quantidade_maxima_vagas",
        )
        widgets = {
            "titulo": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Ex.: Caminhada pelo Centro Histórico",
                }
            ),
            "descricao": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 5,
                    "placeholder": "Descreva o roteiro, o que levar, a proposta da visita...",
                }
            ),
            "local": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Ex.: Praça Sete de Setembro — Natal/RN",
                }
            ),
            "ponto_encontro": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Ex.: Em frente ao Palácio Felipe Camarão",
                }
            ),
            "imagem": forms.ClearableFileInput(
                attrs={"class": "form-control", "accept": "image/*"}
            ),
            "data_hora": forms.DateTimeInput(
                attrs={"class": "form-control", "type": "datetime-local"},
                format=INPUT_DATA_HORA,
            ),
            "data_fim_inscricao": forms.DateTimeInput(
                attrs={"class": "form-control", "type": "datetime-local"},
                format=INPUT_DATA_HORA,
            ),
            "duracao_estimada": forms.NumberInput(
                attrs={"class": "form-control", "min": 1, "step": 15}
            ),
            "quantidade_maxima_vagas": forms.NumberInput(
                attrs={"class": "form-control", "min": 1}
            ),
        }
        labels = {
            "titulo": "Título do evento",
            "descricao": "Descrição",
            "local": "Local",
            "ponto_encontro": "Ponto de encontro",
            "imagem": "Imagem de capa",
            "data_hora": "Data e horário do evento",
            "data_fim_inscricao": "Inscrições até",
            "duracao_estimada": "Duração estimada (minutos)",
            "quantidade_maxima_vagas": "Quantidade de vagas",
        }
        help_texts = {
            "imagem": "Opcional. Formatos JPG, PNG ou WEBP.",
            "data_fim_inscricao": "O prazo deve terminar antes do início do evento.",
            "duracao_estimada": "Tempo aproximado da visita, em minutos.",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for campo in ("data_hora", "data_fim_inscricao"):
            self.fields[campo].input_formats = [
                INPUT_DATA_HORA,
                "%Y-%m-%dT%H:%M:%S",
            ]

        self.fields["ponto_encontro"].required = False
        self.fields["imagem"].required = False

    def clean_imagem(self):
        imagem = self.cleaned_data.get("imagem")
        if imagem and hasattr(imagem, "size") and imagem.size > 5 * 1024 * 1024:
            raise forms.ValidationError("A imagem deve ter no máximo 5 MB.")
        return imagem


class InscricaoForm(forms.Form):
    """Formulário público de inscrição em um evento."""

    nome = forms.CharField(
        label="Nome completo",
        max_length=150,
        widget=forms.TextInput(
            attrs={
                "class": "form-control form-control-lg",
                "placeholder": "Como você gostaria de ser chamado(a)?",
                "autocomplete": "name",
            }
        ),
    )
    email = forms.EmailField(
        label="E-mail",
        widget=forms.EmailInput(
            attrs={
                "class": "form-control form-control-lg",
                "placeholder": "voce@exemplo.com",
                "autocomplete": "email",
            }
        ),
    )
    telefone = forms.CharField(
        label="Telefone / WhatsApp",
        max_length=20,
        min_length=8,
        widget=forms.TextInput(
            attrs={
                "class": "form-control form-control-lg",
                "placeholder": "(84) 99999-9999",
                "autocomplete": "tel",
            }
        ),
    )

    def clean_nome(self):
        nome = self.cleaned_data["nome"].strip()
        if len(nome.split()) < 2:
            raise forms.ValidationError("Informe o nome completo.")
        return nome

    def clean_telefone(self):
        telefone = self.cleaned_data["telefone"].strip()
        if len([c for c in telefone if c.isdigit()]) < 8:
            raise forms.ValidationError("Informe um telefone válido com DDD.")
        return telefone
