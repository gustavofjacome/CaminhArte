"""Cria ou atualiza o superusuário inicial no deploy do Render."""

import os

from django.contrib.auth import get_user_model


def run():
    User = get_user_model()
    email = os.environ.get("ADMIN_EMAIL", "admin@caminharte.com").strip().lower()
    password = os.environ.get("ADMIN_PASSWORD", "").strip()

    if not password:
        print(
            "Aviso: variável ADMIN_PASSWORD não definida; criação de superusuário ignorada."
        )
        return

    usuario = User.objects.filter(email=email).first()
    if usuario is None:
        User.objects.create_superuser(
            email=email,
            password=password,
            nome="Administrador CaminArte",
        )
        print(f"Superusuário '{email}' criado com sucesso.")
    else:
        usuario.is_staff = True
        usuario.is_superuser = True
        usuario.is_active = True
        usuario.set_password(password)
        usuario.save()
        print(f"Superusuário '{email}' atualizado com sucesso.")
