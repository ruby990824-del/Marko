from django.urls import path
from . import views

app_name = 'products'

urlpatterns = [
    # 1. Página Principal
    path('', views.home, name='home'),
    
    # 2. SECCIÓN DE REBAJAS (Debe ir antes de los slugs)
    path('ofertas/', views.ofertas_list, name='ofertas_list'), 
    
    # 3. Listado General
    path('tienda/', views.product_list, name='product_list'),
    
    # 4. Detalle y Categorías (Slugs al final)
    path('<int:id>/<slug:slug>/', views.product_detail, name='product_detail'),
    path('<slug:category_slug>/', views.product_list, name='product_list_by_category'),
]