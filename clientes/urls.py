from django.urls import path
from . import views

urlpatterns = [
    path('registrar/', views.registrar_cliente, name='registrar_cliente'),
    path('lista/', views.lista_clientes, name='lista_clientes'),
]
