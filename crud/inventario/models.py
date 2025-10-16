#Definir el modelo de datos para los productos
from django.db import models
from django.core.validators import MaxLengthValidator

class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    cantidad = models.IntegerField()
    codigo = models.CharField(max_length=10, default="")
    rut = models.CharField(max_length=10,default="")
    NomCli = models.CharField(max_length=100, blank=True, default="NoHabitual")

    def __str__(self):
        return self.nombre
