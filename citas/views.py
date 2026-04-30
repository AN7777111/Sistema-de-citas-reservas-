
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import CitaForm

from datetime import timedelta
from django.utils import timezone

from django import forms


@login_required
def agendar_cita(request):
	if request.method == 'POST':
		form = CitaForm(request.POST)
		if form.is_valid():
			form.save()
			return redirect('lista_citas')
	else:
		form = CitaForm()
	return render(request, 'citas/agendar_cita.html', {'form': form})

@login_required
def lista_citas(request):
	from .models import Cita
	citas = Cita.objects.all().order_by('fecha', 'hora_inicio')
	return render(request, 'citas/lista_citas.html', {'citas': citas})




class ConsultaFechaForm(forms.Form):
	fecha = forms.DateField(label='Fecha', widget=forms.DateInput(attrs={'type': 'date'}))

@login_required
def citas_por_fecha(request):
	citas = None
	desde = None
	hasta = None
	from .forms import ConsultaRangoFechasForm
	if request.method == 'POST':
		form = ConsultaRangoFechasForm(request.POST)
		if form.is_valid():
			desde = form.cleaned_data['desde']
			hasta = form.cleaned_data['hasta']
			from .models import Cita
			citas = Cita.objects.filter(fecha__gte=desde, fecha__lte=hasta).order_by('fecha', 'hora_inicio')
	else:
		form = ConsultaRangoFechasForm()
	return render(request, 'citas/citas_por_fecha.html', {'form': form, 'citas': citas, 'desde': desde, 'hasta': hasta})


# Visualización tipo calendario (semana actual)


@login_required
def calendario_citas(request):
	today = timezone.now().date()
	start_week = today - timedelta(days=today.weekday())
	days = [start_week + timedelta(days=i) for i in range(7)]
	dias_es = ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado', 'Domingo']
	days_es = [
		{'fecha': day, 'nombre': dias_es[day.weekday()]} for day in days
	]
	from .models import Cita
	citas_por_dia = {day['fecha']: Cita.objects.filter(fecha=day['fecha']).order_by('hora_inicio') for day in days_es}
	return render(request, 'citas/calendario_citas.html', {'days': days_es, 'citas_por_dia': citas_por_dia})
