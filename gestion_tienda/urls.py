from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

# --- ¡NUEVAS IMPORTACIONES! ---
# Añade estas dos líneas al principio de tus importaciones
from django.conf import settings
from django.conf.urls.static import static
# -------------------------------

urlpatterns = [
    path('admin/', admin.site.urls),
    path('inventario/', include('inventario.urls')),
    path('usuarios/', include('usuarios.urls')),
    path('', RedirectView.as_view(url='/inventario/', permanent=True)),
    path('pedidos/', include('pedidos.urls')),
]

# --- ¡NUEVA LÍNEA PARA SERVIR ARCHIVOS MEDIA! ---
# Añade este bloque al final de tu archivo
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

