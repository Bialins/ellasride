from django.shortcuts import render, redirect, get_object_or_404
from .models import Carona, SolicitacaoDeVaga
from ellasride.utils import login_required


@login_required
def buscar_carona(request):
    return render(request, 'rides/buscar.html')


@login_required
def resultado_busca(request):
    origem = request.GET.get('origem')
    destino = request.GET.get('destino')
    data = request.GET.get('data')

    caronas = Carona.objects.filter(
        origem__icontains=origem,
        destino__icontains=destino,
        data_viagem=data
    )

    return render(request, 'rides/resultado.html', {'caronas': caronas})


@login_required
def cadastrar_carona(request):
    usuaria_id = request.session.get('usuaria_id')

    if request.method == "POST":
        Carona.objects.create(
            origem=request.POST['origem'],
            destino=request.POST['destino'],
            data_viagem=request.POST['data_viagem'],
            horario_saida=request.POST['horario_saida'],
            numero_vagas=request.POST['vagas'],
            valor_por_passageira=request.POST['valor'],
            forma_pagamento=request.POST['pagamento'],
            observacoes=request.POST['obs'],
            motorista_id=usuaria_id
        )

        return redirect('/accounts/dashboard/')

    return render(request, 'rides/cadastrar.html')


@login_required
def solicitar_vaga(request, carona_id):
    carona = get_object_or_404(Carona, id=carona_id)
    usuaria_id = request.session.get('usuaria_id')

    SolicitacaoDeVaga.objects.create(
        carona=carona,
        solicitante_id=usuaria_id
    )

    return render(request, 'rides/solicitado.html')
