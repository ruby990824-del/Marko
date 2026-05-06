from django.contrib import admin
from .models import Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    raw_id_fields = ['product'] # Respetado: para buscar productos por ID
    extra = 0

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    # Respetado list_display y añadido mejoras de visualización
    list_display = ['id', 'first_name', 'last_name', 'email',
                    'address', 'postal_code', 'city', 'paid',
                    'created', 'updated']
    
    # Respetado list_filter
    list_filter = ['paid', 'created', 'updated']
    
    # --- LO NUEVO ---
    
    # Buscador potente para encontrar clientes rápido
    search_fields = ['first_name', 'last_name', 'email', 'address']
    
    # Permite marcar como "Pagado" desde la lista sin entrar al pedido
    list_editable = ['paid']
    
    # Ordenar por fecha por defecto (lo más nuevo primero)
    ordering = ['-created']
    
    # Organización por secciones dentro del pedido
    fieldsets = (
        ('Información del Cliente', {
            'fields': (('first_name', 'last_name'), 'email', ('address', 'postal_code', 'city'))
        }),
        ('Estado del Pedido', {
            'fields': ('paid',)
        }),
    )
    
    # Respetado inlines
    inlines = [OrderItemInline]