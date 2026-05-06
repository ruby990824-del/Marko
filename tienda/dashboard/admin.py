from django.shortcuts import render
from products.models import Product
from orders.models import Order
from django.db.models import Sum

def admin_dashboard(request):
    # Estadísticas generales
    # Nota: sumamos 'id' como ejemplo, lo ideal es tener un campo 'total_amount' en Order
    total_ventas = Order.objects.filter(paid=True).aggregate(total=Sum('id'))['total'] or 0 
    pedidos_pendientes = Order.objects.filter(paid=False).count()
    productos_poco_stock = Product.objects.filter(stock__lte=5)
    
    # Lógica de Rebajas del Día
    productos_en_oferta = Product.objects.filter(available=True, discount_price__gt=0)
    total_ofertas = productos_en_oferta.count()

    return render(request, 'dashboard/index.html', {
        'total_ventas': total_ventas,
        'pedidos_pendientes': pedidos_pendientes,
        'productos_poco_stock': productos_poco_stock,
        'productos_en_oferta': productos_en_oferta,
        'total_ofertas': total_ofertas,
        'ultimos_pedidos': Order.objects.all().order_by('-id')[:5],
    })