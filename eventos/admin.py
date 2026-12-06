from django.contrib import admin

from .models import Evento, Inscricao, Participante


@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = (
        "titulo",
        "data_hora",
        "local",
        "status",
        "quantidade_maxima_vagas",
    )
    list_filter = ("status", "data_hora")
    search_fields = ("titulo", "local", "ponto_encontro")
    date_hierarchy = "data_hora"
    autocomplete_fields = ("organizador",)


@admin.register(Participante)
class ParticipanteAdmin(admin.ModelAdmin):
    list_display = ("nome", "email", "telefone", "criado_em")
    search_fields = ("nome", "email", "telefone")


@admin.register(Inscricao)
class InscricaoAdmin(admin.ModelAdmin):
    list_display = ("participante", "evento", "data_inscricao", "situacao")
    list_filter = ("situacao", "evento")
    search_fields = ("participante__nome", "participante__email", "evento__titulo")
    autocomplete_fields = ("evento", "participante")
