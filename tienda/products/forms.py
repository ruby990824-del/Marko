from django import forms
from .models import Product, Category

# Tu variable de estilo original (Mantenida exactamente igual)
DARK_INPUT = (
    'w-full px-5 py-4 rounded-2xl border border-gray-700 '
    'bg-[#111827] text-white focus:outline-none focus:ring-2 '
    'focus:ring-pink-500 transition-all placeholder-gray-500'
)

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        # 1. LISTA DE CAMPOS: Incluye los originales + los 3 nuevos "Premium"
        fields = [
            'category', 'name', 'slug', 'image', 'description', 
            'price', 'discount_price', 'stock', 'available',
            'detailed_description', 'specifications', 'tech_image'
        ]
        
        # 2. WIDGETS: Aplicamos DARK_INPUT a cada uno para que sean editables
        widgets = {
            'category': forms.Select(attrs={'class': DARK_INPUT}),
            'name': forms.TextInput(attrs={'class': DARK_INPUT, 'placeholder': 'Nombre del producto'}),
            'slug': forms.TextInput(attrs={'class': DARK_INPUT}),
            'description': forms.Textarea(attrs={'class': DARK_INPUT, 'rows': 3}),
            'price': forms.NumberInput(attrs={'class': DARK_INPUT}),
            'discount_price': forms.NumberInput(attrs={'class': DARK_INPUT, 'placeholder': '0.00'}),
            'stock': forms.NumberInput(attrs={'class': DARK_INPUT}),
            'image': forms.ClearableFileInput(attrs={'class': DARK_INPUT}),
            'available': forms.CheckboxInput(attrs={'class': 'w-6 h-6 rounded bg-[#111827] border-gray-700 text-pink-500'}),
            
            # NUEVOS CAMPOS PREMIUM (Hacen que el panel deje escribir)
            'detailed_description': forms.Textarea(attrs={
                'class': DARK_INPUT, 
                'rows': 5, 
                'placeholder': 'Descripción estilo Apple...'
            }),
            'specifications': forms.Textarea(attrs={
                'class': DARK_INPUT + ' font-mono', 
                'rows': 4, 
                'placeholder': 'Ficha técnica...'
            }),
            'tech_image': forms.ClearableFileInput(attrs={'class': DARK_INPUT}),
        }

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'slug', 'image']
        widgets = {
            'name': forms.TextInput(attrs={'class': DARK_INPUT}),
            'slug': forms.TextInput(attrs={'class': DARK_INPUT}),
            'image': forms.ClearableFileInput(attrs={'class': DARK_INPUT}),
        }