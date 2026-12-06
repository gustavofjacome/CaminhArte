from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin


class AdminRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    """Restringe a área administrativa aos usuários com perfil de admin."""

    login_url = "login"
    redirect_field_name = "next"

    def test_func(self):
        return self.request.user.is_staff
