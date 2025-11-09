from django.db import models
from django.conf import settings
from inventario.models import Producto

# Create your models here.

class Pedido(models.Model):
    """
    Modelo que representa el pedido completo de un usuario.
    """
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    completado = models.BooleanField(default=False)

    def __str__(self):
        return f"Pedido #{self.id} de {self.usuario.username}"

    @property
    def total_pedido(self):
        """
        Calcula el costo total de todos los artículos en este pedido.
        """
        items = self.detallepedido_set.all()
        total = sum([item.total_item for item in items])
        return total

class DetallePedido(models.Model):
    """
    Modelo que representa un artículo específico (un producto) dentro de un Pedido.
    """
    producto = models.ForeignKey(Producto, on_delete=models.SET_NULL, null=True)
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField(default=1)
    # Guardamos (congelamos) el precio al momento de la compra
    precio_en_compra = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return f"{self.cantidad} x {self.producto.nombre} en Pedido #{self.pedido.id}"

    @property
    def total_item(self):
        """
        Calcula el costo total de este artículo (precio * cantidad).
        """
        # Si el precio fue guardado (congelado), usa ese.
        if self.precio_en_compra:
            return self.precio_en_compra * self.cantidad
        # Si por alguna razón no se guardó, usa el precio actual del producto.
        elif self.producto:
            return self.producto.precio * self.cantidad
        # Si el producto fue eliminado, el total es 0.
        else:
            return 0
