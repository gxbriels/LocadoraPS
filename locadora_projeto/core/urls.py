# core/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('carros/', views.listar_carros, name='listar_carros'),
path('carros/adicionar/', views.adicionar_carro, name='adicionar_carro'),
]