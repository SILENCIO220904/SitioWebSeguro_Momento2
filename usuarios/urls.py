from django.urls import path
# Importamos las vistas de autenticación que vienen con Django
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Ruta para la página de registro
    path('registro/', views.vista_registro, name='registro'),
    
    # RUTA FALTANTE: Le decimos a Django que use su vista de Login y nuestra plantilla
    path('login/', auth_views.LoginView.as_view(template_name='usuarios/login.html'), name='login'),
    
    # RUTA FALTANTE: Le decimos a Django que use su vista de Logout y nuestra plantilla
    path('logout/', auth_views.LogoutView.as_view(template_name='usuarios/logout.html'), name='logout'),
]