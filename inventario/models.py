from django.db import models

# El modelo Proveedor se queda exactamente igual
class Proveedor(models.Model):
    nombre = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)

    def __str__(self):
        return self.nombre

# Modificamos el modelo Producto
class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField()
    proveedor = models.ForeignKey(Proveedor, on_delete=models.CASCADE)
    
    # --- ¡NUEVO CAMPO DE IMAGEN! ---
    # Este campo guardará la ruta a la imagen que subamos
    imagen = models.ImageField(upload_to='productos/', null=True, blank=True)
    # -------------------------------

    def __str__(self):
        return f"{self.nombre} (${self.precio})"

