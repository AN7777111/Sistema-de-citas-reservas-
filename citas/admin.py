from django.contrib import admin
from .models import Cita

@admin.register(Cita)
class CitaAdmin(admin.ModelAdmin):
	list_display = ('cliente', 'fecha', 'hora_inicio', 'hora_fin', 'descripcion')

# Register your models here.
