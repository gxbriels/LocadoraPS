# core/forms.py
from django import forms
from .models import Carro

class CarroForm(forms.ModelForm):
    class Meta:
        model = Carro
        fields = ['modelo', 'ano', 'placa', 'cor']