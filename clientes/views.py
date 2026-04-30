
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import ClienteForm

@login_required
def registrar_cliente(request):
	if request.method == 'POST':
		form = ClienteForm(request.POST)
		if form.is_valid():
			form.save()
			return redirect('lista_clientes')
	else:
		form = ClienteForm()
	return render(request, 'clientes/registrar_cliente.html', {'form': form})

@login_required
def lista_clientes(request):
	from .models import Cliente
	clientes = Cliente.objects.all()
	return render(request, 'clientes/lista_clientes.html', {'clientes': clientes})
