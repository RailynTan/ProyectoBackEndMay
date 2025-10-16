#Registrar el modelo Producto para que sea accesible desde el panel de administracion 
from django.contrib import admin
from .models import Producto

admin.site.register(Producto)
