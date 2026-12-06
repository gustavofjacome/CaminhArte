from django.contrib.auth import authenticate, login, logout


class CredenciaisInvalidas(Exception):
    """Lançada quando o e-mail/senha informados não são válidos."""


class UsuarioService:
    """Regras de negócio relacionadas aos organizadores do CaminArte."""

    _instancia = None

    @classmethod
    def get_instancia(cls):
        if cls._instancia is None:
            cls._instancia = cls()
        return cls._instancia

    # ------------------------------------------------------------------ login
    def autenticar(self, request, email, senha):
        email = (email or "").strip().lower()
        user = authenticate(request, username=email, password=senha)

        if user is None:
            raise CredenciaisInvalidas("E-mail ou senha incorretos.")

        if not user.is_active:
            raise CredenciaisInvalidas("Esta conta está desativada.")

        if not user.is_staff:
            raise CredenciaisInvalidas(
                "Esta conta não possui permissão para acessar a área administrativa."
            )

        login(request, user)
        return user

    def sair(self, request):
        logout(request)
