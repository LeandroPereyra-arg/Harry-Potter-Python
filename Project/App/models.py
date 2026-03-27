from django.db import models
from django.utils import timezone

# Create your models here.
CATEGORIA_CHOICES = [
    ('Vestimenta', 'Vestimenta'),
    ('Accesorios', 'Accesorios'),
    ('Libros', 'Libros'),
    ('Pociones', 'Pociones'),
    ('Varitas', 'Varitas'),
]

class Producto(models.Model):
    Codigo = models.AutoField(primary_key=True)
    Nombre = models.CharField(max_length=100)
    Precio = models.FloatField()
    Cantidad = models.IntegerField()
    Descripcion = models.TextField(default='Sin descripción')
    Categoria = models.CharField(
        max_length=20,
        choices=CATEGORIA_CHOICES,
        default='Accesorios'
    )
    FechaIngreso = models.DateField(default=timezone.now)
    
    class Meta:
        ordering = ['-FechaIngreso']
        verbose_name_plural = 'Productos'
    
    def __str__(self):
        return self.Nombre