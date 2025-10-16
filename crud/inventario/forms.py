#Definir el formulario del modelo Producto para facilitar la creacion y edicion de los productos para las vistas 
from django import forms
from .models import Producto
class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['nombre', 'precio', 'cantidad', 'codigo', 'rut', 'NomCli']