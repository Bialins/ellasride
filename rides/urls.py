from django.urls import path
from . import views

urlpatterns = [
    path('buscar/', views.buscar_carona, name='buscar_carona'),
    path('resultado/', views.resultado_busca, name='resultado_busca'),
    path('cadastrar/', views.cadastrar_carona, name='cadastrar_carona'),
    path('solicitar/<int:carona_id>/', views.solicitar_vaga, name='solicitar_vaga'),
]


