from django.urls import path
# ------> * Todas las Funciones
from .views import Home, Productos, AgregarProducto

urlpatterns = [
    # 'url', Funcion, Nombre para HTML
    path('', Home, name='Inicio'),
    path('productos/', Productos, name='Productos'),
    path('agregar-producto/', AgregarProducto, name='AgregarProducto'),
]