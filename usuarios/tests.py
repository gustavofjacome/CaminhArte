from django.test import TestCase
from django.urls import reverse

from .models import Organizador
from .services import CredenciaisInvalidas, UsuarioService


class UsuarioServiceTests(TestCase):
    def test_autenticar_com_senha_incorreta(self):
        Organizador.objects.create_user(
            email="admin@caminharte.com",
            password="senha123",
            nome="Admin",
            is_staff=True,
        )

        with self.assertRaises(CredenciaisInvalidas):
            UsuarioService.get_instancia().autenticar(
                None, "admin@caminharte.com", "senha-errada"
            )

    def test_nao_autentica_usuario_sem_permissao_administrativa(self):
        Organizador.objects.create_user(
            email="visitante@caminharte.com",
            password="senha123",
            nome="Visitante",
        )

        with self.assertRaises(CredenciaisInvalidas):
            UsuarioService.get_instancia().autenticar(
                None, "visitante@caminharte.com", "senha123"
            )

    def test_modelo_tem_email_como_identificador(self):
        nomes_de_campos = {campo.name for campo in Organizador._meta.get_fields()}
        self.assertEqual(Organizador.USERNAME_FIELD, "email")
        self.assertNotIn("username", nomes_de_campos)


class AcessoAdministrativoViewTests(TestCase):
    def test_cadastro_publico_nao_existe(self):
        resposta = self.client.get("/painel/cadastro/")

        self.assertEqual(resposta.status_code, 404)

    def test_tela_de_login_nao_exibe_link_para_cadastro(self):
        resposta = self.client.get(reverse("login"))

        self.assertEqual(resposta.status_code, 200)
        self.assertNotContains(resposta, "Criar cadastro")
        self.assertContains(resposta, "restrito à administração")


class ContaViewTests(TestCase):
    def setUp(self):
        self.usuario = Organizador.objects.create_user(
            email="organizador@caminharte.com",
            password="senha-antiga-827",
            nome="Nome original",
            is_staff=True,
        )
        self.client.force_login(self.usuario)

    def test_pagina_da_conta_exige_autenticacao(self):
        self.client.logout()

        resposta = self.client.get(reverse("conta"))

        self.assertEqual(resposta.status_code, 302)
        self.assertIn(reverse("login"), resposta.url)

    def test_pagina_exibe_campos_de_nome_e_senha(self):
        resposta = self.client.get(reverse("conta"))

        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "Nome completo")
        self.assertContains(resposta, "Senha atual")
        self.assertContains(resposta, "Confirmar nova senha")

    def test_atualizar_nome_preserva_senha(self):
        resposta = self.client.post(
            reverse("conta"),
            {"acao": "nome", "nome": "  Nome atualizado  "},
        )

        self.assertRedirects(resposta, reverse("conta"))
        self.usuario.refresh_from_db()
        self.assertEqual(self.usuario.nome, "Nome atualizado")
        self.assertTrue(self.usuario.check_password("senha-antiga-827"))

    def test_atualizar_senha_preserva_sessao(self):
        nova_senha = "NovaSenha-segura-438!"
        resposta = self.client.post(
            reverse("conta"),
            {
                "acao": "senha",
                "old_password": "senha-antiga-827",
                "new_password1": nova_senha,
                "new_password2": nova_senha,
            },
        )

        self.assertRedirects(resposta, reverse("conta"))
        self.usuario.refresh_from_db()
        self.assertTrue(self.usuario.check_password(nova_senha))
        self.assertEqual(
            self.client.session["_auth_user_id"], str(self.usuario.pk)
        )

    def test_senha_atual_incorreta_nao_altera_senha(self):
        resposta = self.client.post(
            reverse("conta"),
            {
                "acao": "senha",
                "old_password": "senha-incorreta",
                "new_password1": "NovaSenha-segura-438!",
                "new_password2": "NovaSenha-segura-438!",
            },
        )

        self.assertEqual(resposta.status_code, 200)
        self.usuario.refresh_from_db()
        self.assertTrue(self.usuario.check_password("senha-antiga-827"))
        self.assertTrue(resposta.context["senha_form"].errors)
