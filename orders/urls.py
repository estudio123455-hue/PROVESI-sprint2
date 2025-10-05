# Importa la función path para definir rutas URL
from django.urls import path
# Importa las vistas desde el archivo views.py de esta app
from .views import index, update_status

# Lista de patrones de URL para la aplicación orders
urlpatterns = [
    # Ruta raíz ("") que apunta a la vista index
    # name="index" permite referenciar esta ruta por nombre en templates y código
    path("", index, name="index"),
    
    # Ruta para actualizar el estado de una orden
    # <str:ref> captura un parámetro de tipo string llamado "ref" de la URL
    # Ejemplo: orders/ORD-123/status -> ref="ORD-123"
    # name="update_status" permite referenciar esta ruta por nombre
    path("orders/<str:ref>/status", update_status, name="update_status"),
]