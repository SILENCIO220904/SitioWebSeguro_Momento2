from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Pedido, DetallePedido
from inventario.models import Producto

# Create your views here.

@login_required
def agregar_al_carrito(request, producto_id):
    """
    Añade un producto al carrito (Pedido no completado) del usuario.
    """
    producto = get_object_or_404(Producto, id=producto_id)
    
    pedido, creado_pedido = Pedido.objects.get_or_create(
        usuario=request.user, 
        completado=False
    )
    
    detalle, creado_detalle = DetallePedido.objects.get_or_create(
        pedido=pedido,
        producto=producto
    )
    
    if creado_detalle:
        detalle.precio_en_compra = producto.precio
    else:
        detalle.cantidad += 1
    
    detalle.save()
    
    return redirect('ver-carrito') # Modificado para redirigir al carrito

@login_required
def ver_carrito(request):
    """
    Muestra el carrito de compras activo del usuario.
    """
    items_carrito = []
    total_carrito = 0
    try:
        # Busca el pedido activo (no completado) del usuario
        pedido_activo = Pedido.objects.get(usuario=request.user, completado=False)
        items_carrito = pedido_activo.detallepedido_set.all()
        total_carrito = pedido_activo.total_pedido
    except Pedido.DoesNotExist:
        # Si no hay pedido, el carrito está vacío
        pass 

    context = {
        'items_carrito': items_carrito,
        'total_carrito': total_carrito
    }
    return render(request, 'pedidos/carrito.html', context)

@login_required
def eliminar_del_carrito(request, detalle_id):
    """
    Elimina un artículo (DetallePedido) específico del carrito.
    """
    # 1. Encontrar el artículo específico que se quiere borrar
    detalle = get_object_or_404(DetallePedido, id=detalle_id)
    
    # 2. Comprobación de seguridad: ¿Este artículo pertenece al usuario?
    if detalle.pedido.usuario == request.user:
        # 3. Si es así, bórralo
        detalle.delete()
        # (Opcional: añadir un mensaje de éxito)
    
    # 4. Devolver al usuario a su carrito
    return redirect('ver-carrito')

