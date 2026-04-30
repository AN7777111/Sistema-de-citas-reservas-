from django.urls import path
from . import views

urlpatterns = [
    path('agendar/', views.agendar_cita, name='agendar_cita'),
    path('lista/', views.lista_citas, name='lista_citas'),
    path('por-fecha/', views.citas_por_fecha, name='citas_por_fecha'),
    path('calendario/', views.calendario_citas, name='calendario_citas'),
]
