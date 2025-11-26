from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Usuaria
from rides.models import Carona, SolicitacaoDeVaga
from ellasride.utils import login_required


# ============================
# PASSO 1 DO CADASTRO
# ============================
def cadastro_passo1(request):
    if request.method == "POST":
        nome = request.POST.get("nome_completo")
        cpf = request.POST.get("cpf")
        data_nascimento = request.POST.get("data_nascimento")
        email = request.POST.get("email")
        telefone = request.POST.get("telefone")
        senha = request.POST.get("senha")

        # SALVAR NA SESSÃO
        request.session["cadastro_temp"] = {
            "nome_completo": nome,
            "cpf": cpf,
            "data_nascimento": data_nascimento,
            "email": email,
            "telefone": telefone,
            "senha": senha,
        }

        return redirect("/accounts/cadastro/passo2/")

    return render(request, "accounts/cadastro_passo1.html")


# ============================
# PASSO 2 DO CADASTRO
# ============================
def cadastro_passo2(request):
    dados = request.session.get("cadastro_temp")

    # Se não existir dados → volta para passo1
    if not dados:
        messages.error(request, "Finalize o passo 1 para continuar.")
        return redirect("/accounts/cadastro/passo1/")

    if request.method == "POST":
        cep = request.POST.get("cep")
        logradouro = request.POST.get("logradouro")
        numero = request.POST.get("numero")
        bairro = request.POST.get("bairro")
        municipio = request.POST.get("municipio")
        estado = request.POST.get("estado")
        complemento = request.POST.get("complemento")

        # VERIFICAÇÕES
        if Usuaria.objects.filter(email=dados["email"]).exists():
            messages.error(request, "Este e-mail já está cadastrado.")
            return redirect("/accounts/cadastro/passo1/")

        if Usuaria.objects.filter(cpf=dados["cpf"]).exists():
            messages.error(request, "Este CPF já está cadastrado.")
            return redirect("/accounts/cadastro/passo1/")

        # Salvar usuária
        usuaria = Usuaria.objects.create(
            nome_completo=dados["nome_completo"],
            cpf=dados["cpf"],
            data_nascimento=dados["data_nascimento"],
            email=dados["email"],
            telefone=dados["telefone"],
            senha=dados["senha"],

            cep=cep,
            logradouro=logradouro,
            numero=numero,
            bairro=bairro,
            municipio=municipio,
            estado=estado,
            complemento=complemento,
        )

        del request.session["cadastro_temp"]

        messages.success(request, "Conta criada com sucesso! Faça login.")
        return redirect("/accounts/login/")

    return render(request, "accounts/cadastro_passo2.html")


# ============================
# LOGIN
# ============================
def login_usuario(request):
    if request.method == "POST":
        email = request.POST.get("email")
        senha = request.POST.get("senha")

        try:
            usuaria = Usuaria.objects.get(email=email)
        except Usuaria.DoesNotExist:
            messages.error(request, "Usuária não encontrada.")
            return redirect("login")

        if usuaria.senha != senha:
            messages.error(request, "Senha incorreta.")
            return redirect("login")

        request.session["usuaria_id"] = usuaria.id
        request.session["usuaria_nome"] = usuaria.nome_completo

        return redirect("/accounts/dashboard/")

    return render(request, "accounts/login.html")


# ============================
# LOGOUT
# ============================
def logout_usuario(request):
    request.session.flush()
    return redirect("/accounts/login/")


# ============================
# DASHBOARD
# ============================
@login_required
def dashboard(request):
    return render(request, "accounts/dashboard.html")


# ============================
# PERFIL
# ============================
@login_required
def meu_perfil(request):
    usuaria = Usuaria.objects.get(id=request.session["usuaria_id"])
    return render(request, "accounts/perfil.html", {"usuaria": usuaria})


# ============================
# AVALIAÇÕES
# ============================
@login_required
def minhas_avaliacoes(request):
    usuaria = Usuaria.objects.get(id=request.session["usuaria_id"])
    avaliacoes = usuaria.recebeu_avaliacoes.all() if hasattr(usuaria, "recebeu_avaliacoes") else []
    return render(request, "accounts/avaliacoes.html", {"avaliacoes": avaliacoes})


# ============================
# MINHAS CARONAS
# ============================
@login_required
def minhas_caronas(request):
    usuaria_id = request.session["usuaria_id"]
    caronas = Carona.objects.filter(motorista_id=usuaria_id)
    return render(request, "accounts/minhas_caronas.html", {"caronas": caronas})


# ============================
# SOLICITAÇÕES
# ============================
@login_required
def minhas_solicitacoes(request):
    usuaria_id = request.session["usuaria_id"]
    solicitacoes = SolicitacaoDeVaga.objects.filter(solicitante_id=usuaria_id)
    return render(request, "accounts/solicitacoes.html", {"solicitacoes": solicitacoes})
