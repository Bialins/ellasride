from django import forms
from .models import Usuaria


class CadastroPasso1Form(forms.ModelForm):
    class Meta:
        model = Usuaria
        fields = ['cpf', 'nome_completo', 'data_nascimento',
                  'email', 'telefone', 'senha']


class CadastroPasso2Form(forms.ModelForm):
    class Meta:
        model = Usuaria
        fields = ['cep', 'logradouro', 'numero',
                  'bairro', 'municipio', 'estado', 'complemento']
