from django import forms

class CartAddProductForm(forms.Form):
    # Dejamos quantity vacío al principio para llenarlo dinámicamente
    quantity = forms.TypedChoiceField(
        coerce=int,
        label='Cantidad'
    )
    override = forms.BooleanField(
        required=False,
        initial=False,
        widget=forms.HiddenInput
    )

    def __init__(self, *args, **kwargs):
        # Extraemos el stock
        self.stock = kwargs.pop('stock', 0)
        super().__init__(*args, **kwargs)
        
        # Creamos las opciones dinámicamente basadas en el stock real
        # Si el stock es 0, la opción será 0, si es 50, llegará a 50
        if self.stock > 0:
            # Limitamos el selector a 20 o al máximo de stock si es menor
            # O puedes quitar el 'min' y dejar que el rango sea 'self.stock + 1'
            choices = [(i, str(i)) for i in range(1, self.stock + 1)]
        else:
            choices = [(0, 'Sin stock')]
            
        self.fields['quantity'].choices = choices

    def clean_quantity(self):
        quantity = self.cleaned_data.get('quantity')
        # Doble validación de seguridad
        if self.stock is not None and quantity > self.stock:
            raise forms.ValidationError(
                f'Lo sentimos, solo quedan {self.stock} unidades.'
            )
        if quantity == 0:
             raise forms.ValidationError('Producto agotado.')
        return quantity