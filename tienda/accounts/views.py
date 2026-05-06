from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib import messages
from .forms import UserRegistrationForm # Asegúrate de tener este form o usa el de abajo
from django.contrib.auth.decorators import login_required

def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            new_user = form.save()
            # Loguear al usuario automáticamente tras el registro
            login(request, new_user)
            messages.success(request, f'¡Bienvenido {new_user.username}! Tu cuenta ha sido creada.')
            return redirect('products:product_list')
    else:
        form = UserRegistrationForm()
    return render(request, 'accounts/register.html', {'form': form})

@login_required
def cart_add(request, product_id):
    # Tu lógica actual de carrito...
    pass