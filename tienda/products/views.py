from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from .models import Category, Product
from cart.forms import CartAddProductForm

def home(request):
    """
    Vista principal de la tienda con lógica de Opening (Intro).
    Se usa la sesión para que el video solo aparezca la primera vez.
    """
    
    # 1. LÓGICA DEL OPENING (INTRO)
    # Si la sesión no tiene la marca 'intro_vista', redirigimos al video
    if not request.session.get('intro_vista'):
        # Marcamos la sesión como vista para que no se repita en la misma sesión
        request.session['intro_vista'] = True
        return redirect('opening:welcome')

    # 2. LÓGICA DE LA TIENDA (PRODUCTOS Y CATEGORÍAS)
    query = request.GET.get('q')
    categories = Category.objects.all()
    
    # Filtramos solo productos disponibles
    products_base = Product.objects.filter(available=True)

    # Lógica de búsqueda si el usuario usa la barra de búsqueda
    if query:
        featured_products = products_base.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        )
    else:
        # Si no hay búsqueda, mostramos los últimos 4 productos creados
        featured_products = products_base.order_by('-created')[:4]
    
    # Obtenemos productos con oferta (que tienen precio de descuento)
    ofertas_home = products_base.filter(discount_price__gt=0)[:4]
    
    # 3. RENDERIZADO DEL HOME
    return render(request, 'products/home.html', {
        'categories': categories,
        'featured_products': featured_products,
        'ofertas_home': ofertas_home, 
        'query': query
    })

def product_list(request, category_slug=None):
    category = None
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)
    
    query = request.GET.get('q')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')

    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)
    
    if query:
        products = products.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        )
    
    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)
    
    return render(request, 'products/list.html', {
        'category': category,
        'categories': categories,
        'products': products,
        'query': query,
        'min_price': min_price,
        'max_price': max_price
    })

def product_detail(request, id, slug):
    # Buscamos el producto asegurando que esté disponible
    product = get_object_or_404(Product, id=id, slug=slug, available=True)
    
    # --- PASAMOS EL STOCK AL FORMULARIO DE CARRITO ---
    cart_product_form = CartAddProductForm(stock=product.stock)
    
    # Lógica de productos relacionados (misma categoría, excluyendo el actual)
    related_products = Product.objects.filter(
        category=product.category, 
        available=True
    ).exclude(id=product.id)[:4]
    
    # El objeto 'product' ya lleva consigo las 'extra_images' gracias al related_name del modelo
    return render(request, 'products/detail.html', {
        'product': product,
        'cart_product_form': cart_product_form,
        'related_products': related_products 
    })

# --- VISTA DE REBAJAS VISA DÉBITO ---
def ofertas_list(request):
    # Traemos los productos disponibles con precio de descuento (promociones Visa)
    productos_oferta = Product.objects.filter(
        available=True, 
        discount_price__gt=0
    ).order_by('-id') 
    
    categories = Category.objects.all()
    
    return render(request, 'products/ofertas_list.html', {
        'products': productos_oferta,
        'categories': categories,
        'title': 'Grandes Rebajas Visa Débito'
    })