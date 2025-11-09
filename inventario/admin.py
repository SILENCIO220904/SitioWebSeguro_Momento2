from django.contrib import admin

# Register your models here.
    # 1. Importamos nuestros modelos desde el archivo models.py
from .models import Proveedor, Producto

    # 2. Registramos el modelo Proveedor para que aparezca en el admin
admin.site.register(Proveedor)

    # 3. Registramos el modelo Producto para que aparezca en el admin
admin.site.register(Producto)