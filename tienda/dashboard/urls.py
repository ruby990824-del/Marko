from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    # Panel Principal
    path('', views.admin_dashboard, name='index'),
    
    # Productos
    path('product/create/', views.product_create, name='product_create'),
    path('product/edit/<int:id>/', views.product_edit, name='product_edit'),
    path('product/delete/<int:id>/', views.product_delete, name='product_delete'),
    
    # Ofertas y Estrellas (Rebajas Visa)
    path('product/create-offer/', views.product_create_offer, name='product_create_offer'),
    path('product/star/<int:id>/', views.product_toggle_star, name='product_toggle_star'),
    
    # Categorías (Sincronizado con tus nombres en español e inglés)
    path('categoria/editar/<int:id>/', views.category_edit, name='category_edit'),
    path('categoria/crear/', views.category_create, name='category_create'),
    
    # Pedidos
    path('pedidos/', views.order_list, name='order_list'),
    path('pedidos/pagar/<int:id>/', views.order_toggle_payment, name='order_toggle_payment'),
    
]