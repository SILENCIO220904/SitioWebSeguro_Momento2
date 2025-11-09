from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages

def vista_registro(request):
        if request.method == 'POST':
            # Si el formulario ha sido enviado, creamos una instancia con los datos
            form = UserCreationForm(request.POST)
            if form.is_valid():
                # Si el formulario es válido, guardamos al usuario
                form.save()
                username = form.cleaned_data.get('username')
                messages.success(request, f'¡Cuenta creada para {username}! Ahora puedes iniciar sesión.')
                # Redirigimos al usuario a la lista de productos (o a la página de login)
                return redirect('lista-productos')
        else:
            # Si es una petición GET, simplemente creamos un formulario vacío
            form = UserCreationForm()
        
        context = {'form': form}
        return render(request, 'usuarios/registro.html', context)