# Importa el módulo models de Django para crear modelos de base de datos
from django.db import models

# Modelo de base de datos para representar una orden en el sistema WMS
class Order(models.Model):
    # Define las opciones de estado disponibles para una orden
    # Cada tupla contiene (valor_en_bd, etiqueta_legible)
    STATUS_CHOICES = [
        ("PENDING", "Pending"),        # Orden pendiente de procesar
        ("PICKING", "Picking"),        # Orden en proceso de recolección
        ("TO_VERIFY", "To Verify"),    # Orden lista para verificar
        ("VERIFIED", "Verified"),      # Orden verificada
        ("PACKED", "Packed"),          # Orden empaquetada
        ("DISPATCHED", "Dispatched"),  # Orden despachada
        ("DELIVERED", "Delivered"),    # Orden entregada
    ]
    
    # Campo de referencia única de la orden (máximo 64 caracteres)
    # unique=True: garantiza que no haya duplicados en la base de datos
    # db_index=True: crea un índice para búsquedas rápidas por referencia
    ref = models.CharField(max_length=64, unique=True, db_index=True)
    
    # Campo de estado de la orden (máximo 16 caracteres)
    # choices=STATUS_CHOICES: limita los valores a los definidos en STATUS_CHOICES
    # default="PENDING": establece el estado inicial como PENDING
    # db_index=True: crea un índice para filtrar órdenes por estado eficientemente
    status = models.CharField(max_length=16, choices=STATUS_CHOICES, default="PENDING", db_index=True)
    
    # Campo de fecha/hora de última actualización
    # auto_now=True: actualiza automáticamente al valor actual cada vez que se guarda el objeto
    updated_at = models.DateTimeField(auto_now=True)
    city = models.CharField(max_length=60)
    client_name = models.CharField(max_length=100)


    # Método especial que define cómo se representa el objeto como string
    # Se usa en el admin de Django y al imprimir el objeto
    def __str__(self):
        # Retorna una cadena con formato "referencia - estado"
        return f"{self.ref} - {self.status}"