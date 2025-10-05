# Importa el modelo Order desde el módulo models (un nivel arriba en la jerarquía)
from ..models import Order

# Función que actualiza el estado de una orden en la base de datos
def update_order_status(ref: str, new_status: str) -> Order:
    """
    Actualiza el estado de una orden identificada por su referencia.
    
    Camino crítico: mínima lógica + operación de actualización.
    Mantener esta función libre de I/O externo (APIs, correos, etc.)
    
    Args:
        ref: Referencia única de la orden a actualizar
        new_status: Nuevo estado a asignar a la orden
    
    Returns:
        Order: Objeto Order actualizado
    
    Raises:
        Order.DoesNotExist: Si no existe una orden con la referencia proporcionada
    """
    # Busca la orden en la base de datos usando su referencia única
    # Si no existe, lanza la excepción Order.DoesNotExist
    order = Order.objects.get(ref=ref)
    
    # Asigna el nuevo estado al objeto orden (aún no guardado en BD)
    order.status = new_status
    
    # Guarda los cambios en la base de datos
    # update_fields especifica qué campos actualizar (optimización)
    # "updated_at" se actualiza automáticamente por auto_now=True
    order.save(update_fields=["status", "updated_at"])
    
    # Retorna el objeto orden actualizado
    return order