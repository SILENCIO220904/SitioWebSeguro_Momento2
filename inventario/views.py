from django.shortcuts import render, redirect, get_object_or_404
# Importamos el decorador de permisos
from django.contrib.auth.decorators import login_required, permission_required
from .models import Producto, Proveedor
# Importamos nuestro nuevo formulario
from .forms import ProductoForm

# Vista para la lista de productos
def lista_productos(request):
    productos = Producto.objects.all()
    context = {
        'productos': productos
    }
    return render(request, 'inventario/lista_productos.html', context)

# Vista para el detalle de un producto
def detalle_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    context = {
        'producto': producto
    }
    return render(request, 'inventario/detalle_producto.html', context)

# Vista para la lista de proveedores
def lista_proveedores(request):
    proveedores = Proveedor.objects.all()
    context = {
        'proveedores': proveedores
    }
    return render(request, 'inventario/lista_proveedores.html', context)

# -----------------------------------------------------------------
# VISTAS DEL CRUD (¡AQUÍ ESTÁN LAS MODIFICACIONES!)
# -----------------------------------------------------------------

# Vista para CREAR un producto
@login_required
@permission_required('inventario.add_producto', raise_exception=True)
def crear_producto(request):
    if request.method == 'POST':
        # ¡CAMBIO! Añadimos request.FILES para manejar la imagen
        form = ProductoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('lista-productos')
    else:
        form = ProductoForm()
    
    context = {'form': form}
    return render(request, 'inventario/producto_form.html', context)

# Vista para ACTUALIZAR un producto
@login_required
@permission_required('inventario.change_producto', raise_exception=True)
def actualizar_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        # ¡CAMBIO! Añadimos request.FILES para manejar la imagen
        form = ProductoForm(request.POST, request.FILES, instance=producto)
        if form.is_valid():
            form.save()
            return redirect('detalle-producto', pk=producto.pk)
    else:
        form = ProductoForm(instance=producto)
    
    context = {'form': form}
    return render(request, 'inventario/producto_form.html', context)

# Vista para ELIMINAR un producto
@login_required
@permission_required('inventario.delete_producto', raise_exception=True)
def eliminar_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        producto.delete()
        return redirect('lista-productos')
    
    context = {'producto': producto}
    return render(request, 'inventario/producto_confirm_delete.html', context)

