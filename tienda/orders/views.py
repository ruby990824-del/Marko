from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from .models import OrderItem, Order
from .forms import OrderCreateForm
from cart.cart import Cart
from django.conf import settings
from django.http import HttpResponse
from django.template.loader import render_to_string

# 1. Creación de la orden (Ahora protegida para que el usuario esté logueado)
@login_required
def order_create(request):
    cart = Cart(request)
    if not cart:
        return redirect('products:product_list')

    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            # --- VALIDACIÓN DE STOCK ---
            for item in cart:
                product = item['product']
                if product.stock < item['quantity']:
                    messages.error(
                        request, 
                        f'¡Atención! No hay suficiente stock de {product.name}. Solo quedan {product.stock} unidades.'
                    )
                    return redirect('cart:cart_detail')
            
            # Si el stock es correcto, guardamos la orden vinculándola al usuario
            order = form.save(commit=False)
            order.user = request.user
            order.email = request.user.email
            order.save()
            
            # Creamos los items del pedido
            for item in cart:
                OrderItem.objects.create(
                    order=order,
                    product=item['product'],
                    price=item['price'],
                    quantity=item['quantity']
                )
            
            # Guardamos el ID en la sesión y REDIRIGIMOS AL PAGO
            request.session['order_id'] = order.id
            return redirect('orders:payment_process')
        else:
            messages.error(request, 'Por favor, revisa los errores en el formulario.')
    else:
        # Carga de datos iniciales del usuario logueado para facilitar la compra con Visa
        last_order = Order.objects.filter(user=request.user).order_by('-created').first()
        if last_order:
            initial_data = {
                'first_name': last_order.first_name,
                'last_name': last_order.last_name,
                'email': last_order.email,
                'address': last_order.address,
                'postal_code': last_order.postal_code,
                'city': last_order.city,
                'phone': last_order.phone,
            }
        else:
            initial_data = {
                'first_name': request.user.first_name,
                'last_name': request.user.last_name,
                'email': request.user.email
            }
        form = OrderCreateForm(initial=initial_data)
    
    return render(request, 'orders/create.html', {'cart': cart, 'form': form})

# 2. Proceso de pago (Simulación de Visa con validación atómica)
@login_required
def payment_process(request):
    order_id = request.session.get('order_id')
    order = get_object_or_404(Order, id=order_id, user=request.user)
    
    if request.method == 'POST':
        try:
            with transaction.atomic():
                # Re-verificación de stock final antes de cobrar
                for item in order.items.all():
                    product = item.product
                    if product.stock >= item.quantity:
                        product.stock -= item.quantity
                        product.save()
                    else:
                        messages.error(request, f'El producto {product.name} se agotó.')
                        raise Exception("Stock insuficiente")

                # Pago exitoso marcado como pagado
                order.paid = True
                order.save()
                
                # Limpiamos el carrito al confirmar el pago con Visa
                cart = Cart(request)
                cart.clear()
                
                return redirect('orders:payment_completed')

        except Exception:
            return redirect('cart:cart_detail')

    return render(request, 'orders/payment.html', {'order': order})

# 3. Confirmación de pago exitoso
@login_required
def payment_completed(request):
    order_id = request.session.get('order_id')
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'orders/completed.html', {'order': order})

# 4. Historial de órdenes para el usuario (Visa History)
@login_required
def order_list(request):
    orders = Order.objects.filter(user=request.user).order_by('-created')
    return render(request, 'orders/order_list.html', {'orders': orders})

# 5. Detalle de la orden (El que acabamos de diseñar en HTML)
@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'orders/order_detail.html', {'order': order})

# 6. Generación de PDF / Factura
@login_required
def admin_order_pdf(request, order_id):
    # Solo el dueño de la orden o un admin puede ver el PDF
    if request.user.is_staff:
        order = get_object_or_404(Order, id=order_id)
    else:
        order = get_object_or_404(Order, id=order_id, user=request.user)
    
    return render(request, 'orders/pdf.html', {'order': order})

# 7. NUEVA VISTA: Eliminar/Archivar orden (Para liberar espacio en el server)
@login_required
def order_delete(request, order_id):
    if request.user.is_staff: # Solo accesible para ti como admin
        order = get_object_or_404(Order, id=order_id)
        if request.method == 'POST':
            order.delete()
            messages.success(request, 'Orden eliminada y espacio liberado correctamente.')
    return redirect('dashboard')