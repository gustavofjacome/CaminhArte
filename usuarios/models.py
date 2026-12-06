from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models


class OrganizadorManager(BaseUserManager):
    """Gerenciador de usuários em que o e-mail é o identificador de login."""

    use_in_migrations = True

    def _normalizar_email(self, email):
        if not email:
            raise ValueError("O e-mail é obrigatório.")
        return self.normalize_email(email).strip().lower()

    def create_user(self, email, password=None, **extra_fields):
        email = self._normalizar_email(email)
        extra_fields.setdefault("is_staff", False)
        extra_fields.setdefault("is_active", True)

        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("O superusuário precisa ter is_staff=True.")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("O superusuário precisa ter is_superuser=True.")

        return self.create_user(email, password, **extra_fields)


class Organizador(AbstractUser):
    """Integrante do CaminArte responsável pela administração dos eventos."""

    username = None
    email = models.EmailField("e-mail", unique=True)
    nome = models.CharField("nome", max_length=150, blank=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    objects = OrganizadorManager()

    class Meta:
        verbose_name = "organizador"
        verbose_name_plural = "organizadores"
        ordering = ["nome", "email"]

    def __str__(self):
        return self.nome or self.email

    @property
    def nome_exibicao(self):
        return self.nome or self.email.split("@")[0]

    @property
    def iniciais(self):
        partes = (self.nome or self.email).replace("@", " ").split()
        if not partes:
            return "CA"
        if len(partes) == 1:
            return partes[0][:2].upper()
        return (partes[0][0] + partes[-1][0]).upper()
