



from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import LoginForm

def login_view(request):
	if request.user.is_authenticated:
		return redirect('lista_clientes')
	if request.method == 'POST':
		form = LoginForm(request.POST)
		if form.is_valid():
			username = form.cleaned_data['username']
			password = form.cleaned_data['password']
			user = authenticate(request, username=username, password=password)
			if user is not None:
				login(request, user)
				return redirect('lista_clientes')
			else:
				messages.error(request, 'Usuario o contraseña incorrectos.')
	else:
		form = LoginForm()
	return render(request, 'login.html', {'form': form})

def logout_view(request):
	logout(request)
	return redirect('login')

