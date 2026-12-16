from django.contrib.auth.models import AbstractUser
from django.db import models


class Usuario(AbstractUser):
    """Usuário base do sistema. Pode ter um perfil de Cliente e/ou de Lojista."""


class Cliente(models.Model):
    usuario = models.OneToOneField(
        Usuario, on_delete=models.CASCADE, related_name="cliente"
    )

    def __str__(self):
        return str(self.usuario)


class Lojista(models.Model):
    usuario = models.OneToOneField(
        Usuario, on_delete=models.CASCADE, related_name="lojista"
    )

    def __str__(self):
        return str(self.usuario)


class Calendario(models.Model):
    lojista = models.ForeignKey(
        Lojista, on_delete=models.CASCADE, related_name="calendarios"
    )
    from_date = models.DateField()
    to_date = models.DateField()
    # Lista de datas especiais (ex.: feriados, folgas), em formato ISO "YYYY-MM-DD".
    especial_dates = models.JSONField(default=list, blank=True)

    def __str__(self):
        return f"{self.lojista}: {self.from_date} → {self.to_date}"


class Agendamento(models.Model):
    calendario = models.ForeignKey(
        Calendario, on_delete=models.CASCADE, related_name="agendamentos"
    )
    agendado_por = models.ForeignKey(
        Usuario, on_delete=models.CASCADE, related_name="agendamentos"
    )
    data = models.DateTimeField()
    esta_confirmado = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.data:%d/%m/%Y %H:%M} — {self.agendado_por}"


class Pagamento(models.Model):
    class FormaPagamento(models.TextChoices):
        PIX = "pix", "Pix"
        DINHEIRO = "dinheiro", "Dinheiro"
        CARTAO_CREDITO = "cartao_credito", "Cartão de crédito"
        CARTAO_DEBITO = "cartao_debito", "Cartão de débito"

    data = models.DateTimeField()
    pago_por = models.ForeignKey(
        Cliente, on_delete=models.PROTECT, related_name="pagamentos"
    )
    pago_a = models.ForeignKey(
        Lojista, on_delete=models.PROTECT, related_name="pagamentos_recebidos"
    )
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    forma_pagamento = models.CharField(
        max_length=20, choices=FormaPagamento.choices
    )

    def __str__(self):
        return f"{self.valor} ({self.get_forma_pagamento_display()})"
