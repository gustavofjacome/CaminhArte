"""Popula o banco com dados de demonstração do CaminArte.

Uso:
    python manage.py seed_dados
    python manage.py seed_dados --limpar
"""

from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from eventos.models import Evento
from eventos.services import InscricaoService
from usuarios.models import Organizador

ORGANIZADOR_EMAIL = "organizador@caminharte.com"
ORGANIZADOR_SENHA = "caminharte123"


class Command(BaseCommand):
    help = "Cria o administrador de demonstração e eventos de exemplo."

    def add_arguments(self, parser):
        parser.add_argument(
            "--limpar",
            action="store_true",
            help="Remove eventos e inscrições existentes antes de recriar os dados.",
        )

    def handle(self, *args, **options):
        if options["limpar"]:
            Evento.objects.all().delete()
            self.stdout.write(self.style.WARNING("Eventos e inscrições removidos."))

        organizador, criado = Organizador.objects.get_or_create(
            email=ORGANIZADOR_EMAIL,
            defaults={
                "nome": "Equipe CaminArte",
                "is_staff": True,
                "is_superuser": True,
            },
        )
        if criado:
            organizador.set_password(ORGANIZADOR_SENHA)
        # Garante que a conta de demonstração tenha acesso administrativo,
        # inclusive quando já existia antes da restrição de acesso.
        organizador.is_staff = True
        organizador.is_superuser = True
        organizador.save()

        agora = timezone.now()

        definicoes = [
            {
                "titulo": "Caminhada pelo Centro Histórico",
                "descricao": (
                    "Um percurso pelas ruas, praças e edifícios que contam a história "
                    "de Natal. Vamos observar detalhes arquitetônicos, ouvir causos e "
                    "conhecer melhor a formação do centro da cidade.\n\n"
                    "A caminhada é leve, com paradas para conversa e fotografias."
                ),
                "local": "Centro Histórico — Natal/RN",
                "ponto_encontro": "Praça Sete de Setembro, em frente ao Palácio Felipe Camarão",
                "data_hora": agora + timedelta(days=7, hours=3),
                "data_fim_inscricao": agora + timedelta(days=5),
                "duracao_estimada": 150,
                "quantidade_maxima_vagas": 30,
                "inscritos": 8,
            },
            {
                "titulo": "Ribeira: história e mar",
                "descricao": (
                    "A Ribeira guarda memórias do porto, do comércio e da boemia de "
                    "Natal. Nesta visita, caminharemos pelas ruas históricas do bairro "
                    "e observaremos as transformações de uma área tão importante para a "
                    "cidade.\n\nUse roupas leves e calçado confortável."
                ),
                "local": "Ribeira — Natal/RN",
                "ponto_encontro": "Praça Augusto Severo",
                "data_hora": agora + timedelta(days=14, hours=2),
                "data_fim_inscricao": agora + timedelta(days=12),
                "duracao_estimada": 120,
                "quantidade_maxima_vagas": 25,
                "inscritos": 6,
            },
            {
                "titulo": "Alecrim: cores e memórias",
                "descricao": (
                    "O Alecrim é um dos bairros mais tradicionais de Natal. Vamos "
                    "percorrer suas ruas comerciais, conversar com moradores e descobrir "
                    "histórias que atravessam gerações.\n\nUma caminhada para olhar o "
                    "bairro com outros olhos."
                ),
                "local": "Alecrim — Natal/RN",
                "ponto_encontro": "Praça Gentil Ferreira",
                "data_hora": agora + timedelta(days=21, hours=4),
                "data_fim_inscricao": agora + timedelta(days=19),
                "duracao_estimada": 120,
                "quantidade_maxima_vagas": 20,
                "inscritos": 3,
            },
            {
                "titulo": "Ponte de Igapó ao pôr do sol",
                "descricao": (
                    "Um encontro para apreciar o pôr do sol e conversar sobre a relação "
                    "de Natal com o rio Potengi. O percurso é curto, com tempo para "
                    "observação e registro fotográfico.\n\nTraga água e proteção solar."
                ),
                "local": "Ponte de Igapó — Natal/RN",
                "ponto_encontro": "Início da Ponte de Igapó, lado da Zona Norte",
                "data_hora": agora + timedelta(days=28, hours=1),
                "data_fim_inscricao": agora + timedelta(days=26),
                "duracao_estimada": 90,
                "quantidade_maxima_vagas": 18,
                "inscritos": 2,
            },
        ]

        participantes_base = [
            ("Ana Beatriz Souza", "ana.souza@exemplo.com", "(84) 99911-1001"),
            ("Bruno Carvalho", "bruno.carvalho@exemplo.com", "(84) 99911-1002"),
            ("Carla Menezes", "carla.menezes@exemplo.com", "(84) 99911-1003"),
            ("Daniel Fonseca", "daniel.fonseca@exemplo.com", "(84) 99911-1004"),
            ("Eduarda Lima", "eduarda.lima@exemplo.com", "(84) 99911-1005"),
            ("Felipe Araújo", "felipe.araujo@exemplo.com", "(84) 99911-1006"),
            ("Gabriela Nunes", "gabriela.nunes@exemplo.com", "(84) 99911-1007"),
            ("Henrique Dias", "henrique.dias@exemplo.com", "(84) 99911-1008"),
        ]

        servico_inscricao = InscricaoService.get_instancia()
        total_novos = 0

        for definicao in definicoes:
            inscritos = definicao.pop("inscritos")
            evento, criado = Evento.objects.get_or_create(
                titulo=definicao["titulo"],
                defaults={"organizador": organizador, **definicao},
            )

            if not criado:
                self.stdout.write(f"Evento já existente: {evento.titulo}")
                continue

            total_novos += 1
            self.stdout.write(self.style.SUCCESS(f"Evento criado: {evento.titulo}"))

            for nome, email, telefone in participantes_base[:inscritos]:
                try:
                    servico_inscricao.realizar_inscricao(
                        evento.pk,
                        {"nome": nome, "email": email, "telefone": telefone},
                    )
                except Exception as erro:  # noqa: BLE001
                    self.stdout.write(
                        self.style.WARNING(
                            f"  Inscrição de {nome} não realizada: {erro}"
                        )
                    )

        # Evento passado (exemplo de "realizado" no painel)
        Evento.objects.get_or_create(
            titulo="Caminhada de estreia do CaminArte",
            defaults={
                "organizador": organizador,
                "descricao": (
                    "Primeira caminhada piloto do projeto, realizada com um grupo "
                    "reduzido para testar o roteiro e a organização."
                ),
                "local": "Cidade Alta — Natal/RN",
                "ponto_encontro": "Praça André de Albuquerque",
                "data_hora": agora - timedelta(days=10),
                "data_fim_inscricao": agora - timedelta(days=12),
                "duracao_estimada": 120,
                "quantidade_maxima_vagas": 15,
            },
        )

        # Evento cancelado (exemplo de situação no painel)
        Evento.objects.get_or_create(
            titulo="Visita noturna ao bairro da Cidade Alta",
            defaults={
                "organizador": organizador,
                "descricao": (
                    "Visita noturna cancelada em razão de condições climáticas. "
                    "Uma nova data será divulgada em breve."
                ),
                "local": "Cidade Alta — Natal/RN",
                "ponto_encontro": "Praça André de Albuquerque",
                "data_hora": agora + timedelta(days=35),
                "data_fim_inscricao": agora + timedelta(days=33),
                "duracao_estimada": 90,
                "quantidade_maxima_vagas": 20,
                "status": Evento.Status.CANCELADO,
            },
        )

        self.stdout.write("")
        self.stdout.write(
            self.style.SUCCESS(
                f"Dados de demonstração prontos ({total_novos} novo(s) evento(s))."
            )
        )
        self.stdout.write(
            f"Administrador: {ORGANIZADOR_EMAIL} | Senha: {ORGANIZADOR_SENHA}"
        )
