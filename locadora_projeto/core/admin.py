from django.contrib import admin
from .models import Endereco, Locatario, Locacao, Locador, Carro, Seguro

# Register your models here.

admin.site.register(Endereco)
admin.site.register(Locatario)
admin.site.register(Locacao)
admin.site.register(Locador)
admin.site.register(Carro)
admin.site.register(Seguro)
