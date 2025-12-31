from django.db import models

class Usuario(models.Model):
    nome = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    senha = models.CharField(max_length=64)

    def __str__(self):
        return self.nome

class Veiculo(models.Model):
    placa = models.CharField(max_length=7, unique=True)
    modelo = models.CharField(max_length=50)
    marca = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.modelo} - {self.placa}"

class Movimento(models.Model):
    veiculo = models.ForeignKey(Veiculo, on_delete=models.DO_NOTHING)
    data_entrada = models.DateTimeField(auto_now_add=True)
    data_saida = models.DateTimeField(null=True, blank=True)
    valor_pago = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return f"{self.veiculo.placa} - {self.data_entrada}"