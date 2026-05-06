from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        # Lista exacta sin 'marketing_extra_image'
        fields = [
            'category', 'name', 'slug', 'description', 'price', 'stock', 'available', 'image',
            'marketing_title', 'detailed_description', 'tech_image',
            'specs_title', 'specifications', 'discount_price'
        ]
        
        widgets = {
            'category': forms.Select(),
            'name': forms.TextInput(attrs={'placeholder': 'Nombre del producto...'}),
            'slug': forms.TextInput(attrs={'placeholder': 'url-del-producto'}),
            'price': forms.NumberInput(attrs={'step': '0.01'}),
            'discount_price': forms.NumberInput(attrs={'step': '0.01', 'placeholder': 'Precio para Visa Debit'}),
            'stock': forms.NumberInput(),
            'description': forms.Textarea(attrs={'rows': 2, 'placeholder': 'Descripción corta...'}),
            
            'marketing_title': forms.TextInput(attrs={
                'placeholder': 'Ej: DISEÑO ROBUSTO Y ALTO RENDIMIENTO',
                'style': 'color: white !important;' 
            }),
            'detailed_description': forms.Textarea(attrs={
                'rows': 5,
                'placeholder': 'Escribe aquí la descripción de marketing (estilo Apple)...',
                'style': 'color: white !important;'
            }),
            'specs_title': forms.TextInput(attrs={
                'placeholder': 'Ej: ESPECIFICACIONES TÉCNICAS',
                'style': 'color: white !important;'
            }),
            'specifications': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Ej: PESO: 1.2KG | BATERÍA: 24H',
                'style': 'color: white !important;'
            }),
        }