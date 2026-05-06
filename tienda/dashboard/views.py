from django.shortcuts import render, redirect, get_object_or_404
from products.models import Product, Category, ProductImage 
from products.forms import ProductForm, CategoryForm
from orders.models import Order
from django.db.models import Sum, F
from django.contrib import messages
from django.views.decorators.http import require_POST
from decimal import Decimal

# 1. PANEL PRINCIPAL
def admin_dashboard(request):
    query = request.GET.get('search')
    if query:
        all_products = Product.objects.filter(name__icontains=query)
    else:
        all_products = Product.objects.all().order_by('-id')

    productos_en_oferta = Product.objects.filter(discount_price__gt=0)

    # LÓGICA DE PEDIDOS Y RECAUDACIÓN
    pedidos_pagados = Order.objects.filter(paid=True)
    
    # Usamos un try/except para que un error en el cálculo no rompa todo el dashboard
    try:
        # Nota: He usado 'items__price' asumiendo que tu related_name en OrderItem es 'items'
        # Si falla, intenta cambiar 'items' por 'orderitem'
        total_recaudado = pedidos_pagados.aggregate(
            total=Sum(F('items__price') * F('items__quantity'))
        )['total'] or 0
    except Exception:
        total_recaudado = 0

    context = {
        'all_products': all_products,
        'productos_en_oferta': productos_en_oferta,
        'categories': Category.objects.all(),
        'total_ventas': pedidos_pagados.count(), 
        'total_recaudado': total_recaudado,
        'pedidos_pendientes': Order.objects.filter(paid=False).count(),
        # IMPORTANTE: Asegúrate de que tu HTML usa este nombre 'ultimos_pedidos'
        'ultimos_pedidos': Order.objects.all().order_by('-created')[:10],
    }
    return render(request, 'dashboard/index.html', context)

# 2. GESTIÓN DE PRODUCTOS
def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            d_price = request.POST.get('discount_price')
            if d_price and Decimal(d_price) > 0:
                product.discount_price = Decimal(d_price)
            product.save()
            
            extra_images = request.FILES.getlist('extra_images') 
            for f in extra_images:
                ProductImage.objects.create(product=product, image=f)
            messages.success(request, 'Producto creado y listo para pagos con Visa.')
            return redirect('dashboard:index')
    else:
        form = ProductForm()
    return render(request, 'dashboard/product_form.html', {'form': form, 'title': 'Añadir Producto'})

def product_edit(request, id):
    product = get_object_or_404(Product, id=id)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            product = form.save(commit=False)
            
            d_price = request.POST.get('discount_price')
            if d_price and d_price.strip():
                try:
                    product.discount_price = Decimal(d_price.replace(',', '.'))
                except: 
                    product.discount_price = 0
            else:
                product.discount_price = 0

            product.save()

            # Imágenes de la galería
            extra_images = request.FILES.getlist('extra_images')
            for f in extra_images:
                ProductImage.objects.create(product=product, image=f)
                
            messages.success(request, f'Producto "{product.name}" actualizado.')
            return redirect('dashboard:index')
    else:
        form = ProductForm(instance=product)
    return render(request, 'dashboard/product_form.html', {'form': form, 'product': product, 'title': 'Editar Producto'})

def product_delete(request, id):
    product = get_object_or_404(Product, id=id)
    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Producto eliminado.')
        return redirect('dashboard:index')
    return render(request, 'dashboard/product_confirm_delete.html', {'product': product})

# 3. GESTIÓN DE OFERTAS Y ESTRELLAS
def product_create_offer(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            d_price = request.POST.get('discount_price')
            if d_price and Decimal(d_price) > 0:
                product.discount_price = Decimal(d_price)
            else:
                product.discount_price = product.price * Decimal('0.8')
            product.save()
            return redirect('dashboard:index')
    else:
        form = ProductForm()
    return render(request, 'dashboard/product_form.html', {'form': form, 'title': 'Nueva Oferta'})

def product_toggle_star(request, id):
    if request.method == "POST":
        product = get_object_or_404(Product, id=id)
        has_discount = product.discount_price and product.discount_price > 0
        
        if has_discount:
            product.discount_price = Decimal('0.00')
        else:
            if product.price:
                precio_decimal = Decimal(str(product.price))
                porcentaje = Decimal('0.80')
                product.discount_price = precio_decimal * porcentaje
            else:
                product.discount_price = Decimal('0.00')
            
        product.save()
    return redirect('dashboard:index')

# 4. CATEGORÍAS
def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('dashboard:index')
    return render(request, 'dashboard/product_form.html', {'form': CategoryForm(), 'title': 'Crear Categoría'})

def category_edit(request, id):
    category = get_object_or_404(Category, id=id)
    if request.method == 'POST':
        form = CategoryForm(request.POST, request.FILES, instance=category)
        if form.is_valid():
            form.save()
            return redirect('dashboard:index')
    return render(request, 'dashboard/product_form.html', {'form': CategoryForm(instance=category), 'title': 'Editar Categoría'})

# 5. PEDIDOS
def order_list(request):
    # Aquí usamos 'pedidos' para que coincida con tu order_list.html
    pedidos = Order.objects.all().order_by('-created')
    return render(request, 'dashboard/order_list.html', {'pedidos': pedidos})

@require_POST
def order_toggle_payment(request, id):
    pedido = get_object_or_404(Order, id=id)
    pedido.paid = not pedido.paid
    pedido.save()
    # Retorna a la página anterior o al dashboard
    return redirect(request.META.get('HTTP_REFERER', 'dashboard:index'))