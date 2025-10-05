# Importa la clase base AppConfig para configurar aplicaciones Django
from django.apps import AppConfig


# Clase de configuración para la aplicación 'orders'
class OrdersConfig(AppConfig):
    # Define el tipo de campo por defecto para claves primarias automáticas
    default_auto_field = 'django.db.models.BigAutoField'
    
    # Nombre de la aplicación (debe coincidir con el nombre del directorio)
    # Se usa en INSTALLED_APPS del settings.py
    name = 'orders'
