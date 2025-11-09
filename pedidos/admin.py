from django.contrib import admin
from .models import Pedido, DetallePedido

# Esta clase nos permitirá ver los detalles DENTRO del pedido
class DetallePedidoInline(admin.TabularInline):
    model = DetallePedido
    extra = 0 # Para que no muestre formularios extra vacíos
    # Hacemos que los campos no se puedan editar desde aquí (solo ver)
    readonly_fields = ('producto', 'cantidad', 'precio_en_compra', 'total_item')
    can_delete = False # No permitimos borrar items desde el admin (por ahora)

# Esta clase personaliza cómo se ve el modelo Pedido
class PedidoAdmin(admin.ModelAdmin):
    # Campos a mostrar en la lista de pedidos
    list_display = ('id', 'usuario', 'fecha_creacion', 'completado', 'total_pedido')
    # Filtros que aparecerán a la derecha
    list_filter = ('completado', 'fecha_creacion')
    # Campos por los que se puede buscar
    search_fields = ('usuario__username', 'id')
    # Aquí conectamos los detalles para verlos dentro
    inlines = [DetallePedidoInline]

# Registramos nuestros modelos con su configuración personalizada
admin.site.register(Pedido, PedidoAdmin)

# Nota: No necesitamos registrar DetallePedido por separado
# porque ya lo estamos manejando "inline" (dentro) del Pedido.
