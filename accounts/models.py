from django.db import models
from django.core.validators import MinLengthValidator, RegexValidator
from datetime import date
from django.core.exceptions import ValidationError


class Usuaria(models.Model):
    cpf = models.CharField(
        max_length=11,
        unique=True,
        validators=[
            RegexValidator(r'^\d{11}$', 'O CPF deve conter exatamente 11 dígitos numéricos.')
        ],
        verbose_name='CPF'
    )

    nome_completo = models.CharField(max_length=150)
    data_nascimento = models.DateField()

    email = models.EmailField(unique=True)

    telefone = models.CharField(
        max_length=15,
        validators=[
            RegexValidator(r'^\+?\d{10,15}$', 'Informe um telefone válido com DDD.')
        ]
    )

    senha = models.CharField(
        max_length=128,
        validators=[MinLengthValidator(8)]
    )

    cep = models.CharField(
        max_length=8,
        validators=[RegexValidator(r'^\d{8}$', 'O CEP deve conter 8 dígitos numéricos.')]
    )

    logradouro = models.CharField(max_length=120)
    numero = models.CharField(max_length=10)
    bairro = models.CharField(max_length=80)
    municipio = models.CharField(max_length=80)
    estado = models.CharField(max_length=2)
    complemento = models.CharField(max_length=120, blank=True, null=True)

    foto_perfil = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        help_text='Caminho ou URL da foto de perfil.'
    )

    def __str__(self):
        return f'{self.nome_completo} ({self.email})'

    def idade(self):
        hoje = date.today()
        return hoje.year - self.data_nascimento.year - (
            (hoje.month, hoje.day) < (self.data_nascimento.month, self.data_nascimento.day)
        )

    def clean(self):
        if self.idade() < 18:
            raise ValidationError("A usuária deve ter pelo menos 18 anos.")

