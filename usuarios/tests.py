from django.test import TestCase

from .models import Organizador
from .services import CredenciaisInvalidas, UsuarioService


class UsuarioServiceTests(TestCase):
    def test_registrar_organizador(self):
        organizador = UsuarioService.get_instancia().registrar_organizador(
            "novo@caminharte.com", "senha123", "Novo Organizador"
        )

        self.assertEqual(organizador.email, "novo@caminharte.com")
        self.assertEqual(organizador.nome, "Novo Organizador")
        self.assertTrue(organizador.check_password("senha123"))

    def test_nao_permite_email_duplicado(self):
        servico = UsuarioService.get_instancia()
        servico.registrar_organizador("novo@caminharte.com", "senha123", "Novo")

        with self.assertRaises(ValueError):
            servico.registrar_organizador(
                "NOVO@caminharte.com", "outrasenha", "Outro"
            )

    def test_autenticar_com_senha_incorreta(self):
        UsuarioService.get_instancia().registrar_organizador(
            "novo@caminharte.com", "senha123", "Novo"
        )

        with self.assertRaises(CredenciaisInvalidas):
            UsuarioService.get_instancia().autenticar(
                None, "novo@caminharte.com", "senha-errada"
            )

    def test_modelo_tem_email_como_identificador(self):
        nomes_de_campos = {campo.name for campo in Organizador._meta.get_fields()}
        self.assertEqual(Organizador.USERNAME_FIELD, "email")
        self.assertNotIn("username", nomes_de_campos)
