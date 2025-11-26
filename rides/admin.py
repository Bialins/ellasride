from django.contrib import admin
from .models import Carona, SolicitacaoDeVaga


@admin.register(Carona)
class CaronaAdmin(admin.ModelAdmin):
    list_display = (
        'motorista',
        'origem',
        'destino',
        'data_viagem',
        'horario_saida',
        'numero_vagas',
        'valor_por_passageira',
        'forma_pagamento',
    )

    search_fields = ('origem', 'destino', 'motorista__nome_completo')
    list_filter = ('data_viagem', 'forma_pagamento')
    ordering = ('data_viagem',)


@admin.register(SolicitacaoDeVaga)
class SolicitacaoDeVagaAdmin(admin.ModelAdmin):
    list_display = (
        'carona',
        'solicitante',
    )

    search_fields = ('carona__origem', 'carona__destino')
