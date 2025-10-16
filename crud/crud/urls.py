#Incluir las vistas solicitadas solicitadas por la aplicacion inventario 
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", include ("inventario.urls")),
]
