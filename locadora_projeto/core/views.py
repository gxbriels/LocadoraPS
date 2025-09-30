from django.shortcuts import render,redirect
from .models import Carro
from .forms import CarroForm

# Create your views here.

def listar_carros(request):

    carros = Carro.objects.all()

    contexto = {
        'carros': carros
    }

    return render(request, 'core/listar_carros.html', contexto)

def adicionar_carro(request):
    if request.method == 'POST': # Se o formulário foi enviado
        form = CarroForm(request.POST)
        if form.is_valid(): # Se os dados são válidos
            form.save() # Salva o novo carro no banco de dados
            return redirect('listar_carros') # Redireciona para a lista de carros
    else: # Se for a primeira vez que a página é acessada (GET)
        form = CarroForm() # Cria um formulário em branco

    contexto = {'form': form}
    return render(request, 'core/adicionar_carro.html', contexto)