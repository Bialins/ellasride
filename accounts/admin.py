from django.contrib import admin
from .models import Usuaria


@admin.register(Usuaria)
class UsuariaAdmin(admin.ModelAdmin):
    list_display = ('nome_completo', 'email', 'cpf', 'telefone')
    search_fields = ('nome_completo', 'email', 'cpf')
