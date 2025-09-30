from django.db import models

# Create your models here.

class Endereco(models.Model):
    logradouro = models.CharField(max_length=255)
    numero = models.CharField(max_length=20)
    cep = models.CharField(max_length=9)
    bairro = models.CharField(max_length=100)
    cidade = models.CharField(max_length=100)
    estado = models.CharField(max_length=50)
    complemento = models.CharField(max_length=255, blank=True, null= True)

    def __str__(self):
        return  f"{self.logradouro}, {self.numero}"

class Pessoa(models.Model):
    nome = models.CharField(max_length=200)
    cpf = models.CharField(max_length=14, unique=True)
    telefone = models.CharField(max_length=20)
    endereco = models.OneToOneField(Endereco, on_delete=models.CASCADE)

    class Meta:
        abstract = True


class Locador(Pessoa):
    salario = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.nome

class Locatario(Pessoa):
    cnh = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return self.nome

class Carro(models.Model):
    modelo = models.CharField(max_length=120)
    ano = models.IntegerField()
    placa = models.CharField(max_length=10, unique=True)
    cor = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.modelo} - {self.placa}"


class Seguro(models.Model):
    nome = models.CharField(max_length=100)
    categoria = models.CharField(max_length=120)
    cobertura = models.TextField()
    valor = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.nome


class Locacao(models.Model):
    data_inicial = models.DateTimeField()
    data_final = models.DateTimeField()
    carro = models.ForeignKey(Carro, on_delete=models.PROTECT)
    locador = models.ForeignKey(Locador, on_delete=models.PROTECT)
    locatario = models.ForeignKey(Locatario, on_delete=models.PROTECT)
    seguro = models.ForeignKey(Seguro, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"Locação de {self.carro.modelo} para {self.locatario.nome}"

