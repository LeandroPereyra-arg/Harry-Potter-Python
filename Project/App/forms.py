from django import forms
from .models import Producto


class FormularioProductos(forms.ModelForm):
    class Meta:
        model = Producto
        fields = '__all__'
        widgets = {
            'FechaIngreso': forms.DateInput(
                attrs={
                    'type': 'date',
                    'class': 'form-control'
                }
            ),
            'Nombre': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Ingrese el nombre del producto'
                }
            ),
            'Precio': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Ingrese el precio',
                    'step': '0.01'
                }
            ),
            'Cantidad': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Ingrese la cantidad'
                }
            ),
            'Descripcion': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Describa el producto',
                    'rows': 4
                }
            ),
            'Categoria': forms.Select(
                attrs={
                    'class': 'form-control'
                }
            ),
        }
        labels = {
            'Nombre': 'Nombre del Producto',
            'Precio': 'Precio (en Galeones)',
            'Cantidad': 'Cantidad en Stock',
            'Descripcion': 'Descripción',
            'Categoria': 'Categoría',
            'FechaIngreso': 'Fecha de Ingreso',
        }
