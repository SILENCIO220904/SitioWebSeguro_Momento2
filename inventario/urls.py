from django.urls import path
from . import views

urlpatterns = [
    # Rutas existentes
    path('', views.lista_productos, name='lista-productos'),
    path('producto/<int:pk>/', views.detalle_producto, name='detalle-producto'),
    path('proveedores/', views.lista_proveedores, name='lista-proveedores'),
    
    # Rutas CRUD
    path('producto/nuevo/', views.crear_producto, name='crear-producto'),
    path('producto/<int:pk>/editar/', views.actualizar_producto, name='actualizar-producto'),
    
    # ¡NUEVA RUTA! Para Borrar (CRUD)
    path('producto/<int:pk>/eliminar/', views.eliminar_producto, name='eliminar-producto'),
]