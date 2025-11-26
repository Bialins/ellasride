from django.urls import path
from . import views

urlpatterns = [
    path('cadastro/passo1/', views.cadastro_passo1, name='cadastro_passo1'),
    path('cadastro/passo2/', views.cadastro_passo2, name='cadastro_passo2'),

    path('login/', views.login_usuario, name='login'),
    path('logout/', views.logout_usuario, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('perfil/', views.meu_perfil, name='meu_perfil'),
    path('minhas-caronas/', views.minhas_caronas, name='minhas_caronas'),
    path('solicitacoes/', views.minhas_solicitacoes, name='minhas_solicitacoes'),
]

