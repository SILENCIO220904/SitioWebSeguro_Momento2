from django.urls import path
from . import views

urlpatterns = [
    # URL para ver el carrito
    path('carrito/', views.ver_carrito, name='ver-carrito'),
    
    # URL para añadir un producto al carrito
    path('agregar/<int:producto_id>/', views.agregar_al_carrito, name='agregar-carrito'),
    
    # ¡NUEVA RUTA! Para eliminar un artículo específico del carrito
    path('eliminar/<int:detalle_id>/', views.eliminar_del_carrito, name='eliminar-carrito'),
]