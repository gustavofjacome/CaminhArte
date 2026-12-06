import uuid

from django.conf import settings
from django.db import models
from django.db.models import Q
from django.urls import reverse
from django.utils import timezone


class Evento(models.Model):
    """Visita/evento promovido pelo projeto CaminArte."""

    class Status(models.TextChoices):
        ABERTO = "ABERTO", "Inscrições abertas"
        CANCELADO = "CANCELADO", "Cancelado"

    organizador = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="eventos",
        verbose_name="organizador",
    )
    titulo = models.CharField("título", max_length=150)
    descricao = models.TextField("descrição")
    local = models.CharField("local", max_length=200)
    ponto_encontro = models.CharField("ponto de encontro", max_length=200, blank=True)
    imagem = models.ImageField(
        "imagem", upload_to="eventos/%Y/%m/", blank=True, null=True
    )
    data_hora = models.DateTimeField("data e horário")
    data_fim_inscricao = models.DateTimeField("inscrições até")
    duracao_estimada = models.PositiveIntegerField(
        "duração estimada (minutos)", default=120
    )
    quantidade_maxima_vagas = models.PositiveIntegerField("quantidade de vagas")
    status = models.CharField(
        "situação", max_length=20, choices=Status.choices, default=Status.ABERTO
    )
    criado_em = models.DateTimeField("criado em", auto_now_add=True)
    atualizado_em = models.DateTimeField("atualizado em", auto_now=True)

    class Meta:
        verbose_name = "evento"
        verbose_name_plural = "eventos"
        ordering = ["data_hora"]
        indexes = [models.Index(fields=["status", "data_hora"])]

    def __str__(self):
        return f"{self.titulo} ({self.data_hora:%d/%m/%Y})"

    def get_absolute_url(self):
        return reverse("eventos:detalhe", kwargs={"pk": self.pk})

    # ----------------------------------------------------------- contadores
    @property
    def inscritos_ativos(self):
        """Quantidade de inscrições válidas (usa anotação quando disponível)."""
        if hasattr(self, "qtd_inscritos_ativos"):
            return self.qtd_inscritos_ativos
        return self.inscricoes.filter(situacao=Inscricao.Situacao.ATIVA).count()

    @property
    def vagas_disponiveis(self):
        return max(0, self.quantidade_maxima_vagas - self.inscritos_ativos)

    @property
    def lotado(self):
        return self.vagas_disponiveis == 0

    @property
    def percentual_ocupacao(self):
        if not self.quantidade_maxima_vagas:
            return 0
        percentual = (self.inscritos_ativos / self.quantidade_maxima_vagas) * 100
        return min(100, round(percentual))

    @property
    def inscricoes_abertas(self):
        agora = timezone.now()
        return (
            self.status == self.Status.ABERTO
            and not self.lotado
            and agora <= self.data_fim_inscricao
            and agora < self.data_hora
        )

    @property
    def realizado(self):
        return self.data_hora < timezone.now()

    @property
    def status_exibicao(self):
        if self.status == self.Status.CANCELADO:
            return "Cancelado"
        if self.realizado:
            return "Realizado"
        if self.lotado:
            return "Vagas esgotadas"
        if timezone.now() > self.data_fim_inscricao:
            return "Inscrições encerradas"
        return "Inscrições abertas"

    @property
    def status_css(self):
        if self.status == self.Status.CANCELADO:
            return "cancelado"
        if self.realizado:
            return "realizado"
        if self.lotado:
            return "lotado"
        if timezone.now() > self.data_fim_inscricao:
            return "encerrado"
        return "aberto"

    @property
    def dia(self):
        return self.data_hora.strftime("%d")

    @property
    def mes(self):
        meses = (
            "JAN",
            "FEV",
            "MAR",
            "ABR",
            "MAI",
            "JUN",
            "JUL",
            "AGO",
            "SET",
            "OUT",
            "NOV",
            "DEZ",
        )
        return meses[self.data_hora.month - 1]

    @property
    def hora(self):
        return self.data_hora.strftime("%H:%M")


class Participante(models.Model):
    """Pessoa que se inscreve nos eventos. Não precisa possuir conta."""

    nome = models.CharField("nome completo", max_length=150)
    email = models.EmailField("e-mail", unique=True)
    telefone = models.CharField("telefone", max_length=20, blank=True)
    criado_em = models.DateTimeField("criado em", auto_now_add=True)

    class Meta:
        verbose_name = "participante"
        verbose_name_plural = "participantes"
        ordering = ["nome"]

    def __str__(self):
        return f"{self.nome} <{self.email}>"

    def save(self, *args, **kwargs):
        if self.email:
            self.email = self.email.strip().lower()
        super().save(*args, **kwargs)


class Inscricao(models.Model):
    """Inscrição de um participante em um evento do CaminArte."""

    class Situacao(models.TextChoices):
        ATIVA = "ATIVA", "Ativa"
        CANCELADA = "CANCELADA", "Cancelada"

    evento = models.ForeignKey(
        Evento,
        on_delete=models.CASCADE,
        related_name="inscricoes",
        verbose_name="evento",
    )
    participante = models.ForeignKey(
        Participante,
        on_delete=models.CASCADE,
        related_name="inscricoes",
        verbose_name="participante",
    )
    token = models.UUIDField(
        "token de confirmação", default=uuid.uuid4, editable=False, unique=True
    )
    data_inscricao = models.DateTimeField("data da inscrição", auto_now_add=True)
    situacao = models.CharField(
        "situação", max_length=20, choices=Situacao.choices, default=Situacao.ATIVA
    )

    class Meta:
        verbose_name = "inscrição"
        verbose_name_plural = "inscrições"
        ordering = ["-data_inscricao"]
        constraints = [
            models.UniqueConstraint(
                fields=["evento", "participante"],
                condition=Q(situacao="ATIVA"),
                name="inscricao_ativa_unica_por_evento",
            )
        ]

    def __str__(self):
        return f"{self.participante.nome} → {self.evento.titulo}"
