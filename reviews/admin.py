from django.contrib import admin
from .models import Avaliacao

@admin.register(Avaliacao)
class AvaliacaoAdmin(admin.ModelAdmin):
    list_display = ('avaliacao_id', 'viagem', 'avaliadora', 'avaliada', 'nota', 'data_avaliacao')
    search_fields = ('avaliadora__nome_completo', 'avaliada__nome_completo')
    list_filter = ('nota', 'data_avaliacao')
