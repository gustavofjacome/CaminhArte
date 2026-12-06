from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Organizador


@admin.register(Organizador)
class OrganizadorAdmin(UserAdmin):
    ordering = ("email",)
    list_display = ("email", "nome", "is_staff", "is_active")
    search_fields = ("email", "nome")
    list_filter = ("is_staff", "is_superuser", "is_active")

    fieldsets = (
        (None, {"fields": ("email", "password")}),
        ("Dados pessoais", {"fields": ("nome", "first_name", "last_name")}),
        (
            "Permissões",
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                )
            },
        ),
        ("Datas importantes", {"fields": ("last_login", "date_joined")}),
    )

    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": ("email", "nome", "password1", "password2"),
            },
        ),
    )
