from django.db import models
from accounts.models import Usuaria
from django.core.validators import MaxValueValidator, MinValueValidator


class Carona(models.Model):
    origem = models.CharField(max_length=120)
    destino = models.CharField(max_length=120)
    data_viagem = models.DateField()
    horario_saida = models.TimeField()

    numero_vagas = models.IntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(4)
        ]
    )

    valor_por_passageira = models.DecimalField(max_digits=6, decimal_places=2)
    forma_pagamento = models.CharField(max_length=50)
    observacoes = models.TextField(blank=True, null=True)

    motorista = models.ForeignKey(
        Usuaria,
        on_delete=models.CASCADE,
        related_name='caronas_oferecidas'
    )

    def __str__(self):
        return f'{self.origem} → {self.destino}'


class SolicitacaoDeVaga(models.Model):
    carona = models.ForeignKey(Carona, on_delete=models.CASCADE)
    solicitante = models.ForeignKey(Usuaria, on_delete=models.CASCADE)
    data_solicitacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Solicitação de {self.solicitante.nome_completo}'
