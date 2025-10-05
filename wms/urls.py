"""
URL configuration for wms project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
# Importa el sitio de administración de Django
from django.contrib import admin
# Importa las funciones path e include para definir rutas URL
from django.urls import path, include
# Importa la vista health_check desde la app orders
from orders.views import health_check

# Lista de patrones de URL principales del proyecto
urlpatterns = [
    # Ruta para acceder al panel de administración de Django
    # URL: /admin/ -> abre la interfaz de administración
    path('admin/', admin.site.urls),
    
    # Ruta para verificar que el servicio está funcionando
    # URL: /health-check/ -> retorna {"status": "ok"}
    path("health-check/", health_check),
    
    # Incluye todas las rutas definidas en orders/urls.py
    # Esto permite que las rutas de la app orders se agreguen al proyecto
    # Ejemplo: si orders.urls tiene "orders/<ref>/status", será accesible como /orders/<ref>/status
    path("", include("orders.urls")),
]
