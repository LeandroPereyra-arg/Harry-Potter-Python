from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Producto
from .forms import FormularioProductos

# Create your views here.

def Home(request):
    """Vista de la página de inicio"""
    total_productos = Producto.objects.count()
    total_valor = sum(p.Precio * p.Cantidad for p in Producto.objects.all())
    
    context = {
        'total_productos': total_productos,
        'total_valor': total_valor,
    }
    return render(request, 'Inicio.html', context)


def AgregarProducto(request):
    """Vista para agregar un nuevo producto"""
    if request.method == 'POST':
        formulario = FormularioProductos(request.POST)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, '¡Producto agregado exitosamente!')
            return redirect('Productos')
    else:
        formulario = FormularioProductos()
    
    return render(request, 'AgregarProducto.html', {'formulario': formulario})


def Productos(request):
    """Vista para mostrar todos los productos"""
    # Guardamos todos los Productos en una variable
    productos = Producto.objects.all()
    total_productos = productos.count()
    
    # Filtrar por categoría si se proporciona
    categoria = request.GET.get('categoria')
    if categoria:
        productos = productos.filter(Categoria=categoria)
    
    # Obtener todas las categorías para el filtro
    categorias = Producto.CATEGORIA_CHOICES if hasattr(Producto, 'CATEGORIA_CHOICES') else []
    
    data = {
        'tabla': productos,
        'total_productos': total_productos,
        'categoria_filtro': categoria,
    }
    
    return render(request, 'Productos.html', data)
