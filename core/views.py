from django.shortcuts import render, redirect
from .models import Usuario, Veiculo, Movimento
import hashlib
from django.utils import timezone

def login(request):
    status = request.GET.get('status')
    return render(request, 'login.html', {'status': status})

def valida_login(request):
    email = request.POST.get('email')
    senha = request.POST.get('senha')
    senha = hashlib.sha256(senha.encode()).hexdigest()
    
    usuarios = Usuario.objects.filter(email=email).filter(senha=senha)

    if len(usuarios) == 0:
        return redirect('/login/?status=1')
    elif len(usuarios) > 0:
        request.session['usuario'] = usuarios[0].id
        return redirect('/home/')

def sair(request):
    request.session.flush()
    return redirect('/login/')

def cadastro_usuario(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        email = request.POST.get('email')
        senha = request.POST.get('senha')
        senha_hash = hashlib.sha256(senha.encode()).hexdigest()
        
        novo_usuario = Usuario(nome=nome, email=email, senha=senha_hash)
        novo_usuario.save()
        return redirect('/login/')
    return render(request, 'cadastro_usuario.html')

def home(request):
    if request.session.get('usuario'):
        movimentos = Movimento.objects.filter(data_saida__isnull=True)
        return render(request, 'home.html', {'movimentos': movimentos})
    else:
        return redirect('/login/?status=2')

def cadastrar_veiculo(request):
    if request.session.get('usuario'):
        if request.method == 'POST':
            placa = request.POST.get('placa').upper()
            modelo = request.POST.get('modelo').upper()
            marca = request.POST.get('marca').upper()
            
            veiculo = Veiculo(placa=placa, modelo=modelo, marca=marca)
            veiculo.save()
            return redirect('/home/')
        return render(request, 'form_veiculo.html')
    else:
        return redirect('/login/?status=2')

def cadastrar_entrada(request):
    if request.session.get('usuario'):
        veiculos = Veiculo.objects.all()
        
        if request.method == 'POST':
            veiculo_id = request.POST.get('veiculo')
            veiculo_obj = Veiculo.objects.get(id=veiculo_id)
            
            movimento = Movimento(veiculo=veiculo_obj)
            movimento.save()
            return redirect('/home/')
            
        return render(request, 'form_entrada.html', {'veiculos': veiculos})
    else:
        return redirect('/login/?status=2')

def fechar_saida(request, id):
    if request.session.get('usuario'):
        movimento = Movimento.objects.get(id=id)

        if request.method == 'POST':
            valor_hora = request.POST.get('valor_hora')
            
            if not valor_hora:
                valor_hora = 5.0
            else:
                valor_hora = float(valor_hora.replace(',', '.'))

            movimento.data_saida = timezone.now()
            
            diferenca = movimento.data_saida - movimento.data_entrada
            horas = diferenca.total_seconds() / 3600
            
            if horas < 1: 
                horas = 1
            
            movimento.valor_pago = round(horas * valor_hora, 2)
            
            movimento.save()
            return redirect('/home/')
        
        return render(request, 'confirmar_saida.html', {'movimento': movimento})
            
    else:
        return redirect('/login/?status=2')

def historico(request):
    if request.session.get('usuario'):
        movimentos_finalizados = Movimento.objects.filter(data_saida__isnull=False).order_by('-data_saida')
        return render(request, 'historico.html', {'movimentos': movimentos_finalizados})
    else:
        return redirect('/login/?status=2')
    
def deletar_movimento(request, id):
    if request.session.get('usuario'):
        movimento = Movimento.objects.get(id=id)
        movimento.delete()
        return redirect('/home/')
    else:
        return redirect('/login/?status=2')