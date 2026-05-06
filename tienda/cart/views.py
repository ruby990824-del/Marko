from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.contrib import messages
from products.models import Product
from .cart import Cart
from .forms import CartAddProductForm

@require_POST
def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    form = CartAddProductForm(request.POST, stock=product.stock)
    
    if form.is_valid():
        cd = form.cleaned_data
        cart.add(
            product=product,
            quantity=cd['quantity'],
            override_quantity=cd['override']
        )
        messages.success(request, f'¡{product.name} añadido!')
        return redirect(request.META.get('HTTP_REFERER', 'cart:cart_detail'))
    else:
        for error in form.errors.values():
            messages.error(request, error)
        return redirect(request.META.get('HTTP_REFERER', 'cart:cart_detail'))

def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    return redirect('cart:cart_detail')

def cart_detail(request):
    cart = Cart(request)
    cart_has_errors = False
    
    for item in cart:
        product_stock = item['product'].stock
        current_quantity = item['quantity']
        
        # 1. Creamos un formulario con valores iniciales para mostrar el selector
        form = CartAddProductForm(
            initial={'quantity': current_quantity, 'override': True},
            stock=product_stock
        )
        
        # 2. Verificación de seguridad: ¿La cantidad en el carrito supera el stock real?
        if current_quantity > product_stock:
            cart_has_errors = True
            # Re-vinculamos con data para que el formulario muestre el error en el HTML
            form = CartAddProductForm(
                data={'quantity': current_quantity, 'override': True},
                stock=product_stock
            )
            
        item['update_quantity_form'] = form
        
    return render(request, 'cart/detail.html', {
        'cart': cart,
        'cart_has_errors': cart_has_errors
    })