#Configurar las URL creando las rutas 
from django.urls import path
from . import views
urlpatterns = [
    path("", views.lista_productos, name="lista_productos"),
    path("producto/<int:id>/", views.detalle_producto, name="detalle_producto"),
    path("producto/nuevo/", views.nuevo_producto, name="nuevo_producto"),
    path("producto/editar/<int:id>/", views.editar_producto, name="editar_producto"),
    path("producto/eliminar/<int:id>/", views.eliminar_producto, name="eliminar_producto"),
    path("producto/cliente_regular/", views.cliente_regular, name="cliente_regular"),
    path("producto/rec_cliente_regular/", views.rec_cli_reg, name="rec_cli_reg"),
]