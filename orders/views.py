# Importa el módulo json para procesar datos JSON
import json
# Importa clases de respuesta HTTP de Django
from django.http import JsonResponse, HttpResponseBadRequest, HttpResponseNotAllowed
# Importa la función render para renderizar plantillas HTML
from django.shortcuts import render
# Importa decorador para restringir métodos HTTP permitidos
from django.views.decorators.http import require_http_methods
# Importa el modelo Order desde el archivo models.py de esta app
from .models import Order
# Importa la función de lógica de negocio para actualizar el estado de órdenes
from .logic.order_logic import update_order_status

# Vista principal que renderiza la página de inicio
def index(request):
    # Renderiza la plantilla index.html sin datos adicionales (diccionario vacío)
    return render(request, "index.html", {})

# Vista de verificación de salud del servicio
# El parámetro _request tiene guión bajo porque no se usa en la función
def health_check(_request):
    # Retorna una respuesta JSON simple indicando que el servicio está funcionando
    return JsonResponse({"status": "ok"})

# Decorador que restringe esta vista a solo aceptar peticiones POST
@require_http_methods(["POST"])
def update_status(request, ref: str):
    """
    Endpoint para actualizar el estado de una orden.
    POST /orders/<ref>/status
    Body JSON: {"status": "<STATUS>"}
    Retorna 200 con {ref, new_status, updated_at}
    """
    # Bloque try principal para capturar todas las excepciones
    try:
        # Bloque try interno para manejar errores de parseo JSON
        try:
            # Intenta parsear el cuerpo de la petición como JSON
            # Si request.body está vacío, usa "{}" como valor por defecto
            payload = json.loads(request.body or "{}")
        except json.JSONDecodeError:
            # Si el JSON es inválido, retorna error 400 con mensaje
            return HttpResponseBadRequest("invalid json")

        # Extrae el valor del campo "status" del JSON recibido
        new_status = payload.get("status")
        # Verifica que el nuevo estado sea uno de los valores válidos definidos en el modelo
        # Convierte STATUS_CHOICES a diccionario y verifica si new_status está en las claves
        if new_status not in dict(Order.STATUS_CHOICES):
            # Si el estado no es válido, retorna error 400
            return HttpResponseBadRequest("invalid status")

        # Llama a la función de lógica de negocio para actualizar el estado de la orden
        # Pasa la referencia y el nuevo estado como parámetros
        order = update_order_status(ref, new_status)

        # Retorna una respuesta JSON exitosa con los datos de la orden actualizada
        return JsonResponse(
            {
                "ref": order.ref,                              # Referencia de la orden
                "new_status": order.status,                    # Estado actualizado
                "updated_at": order.updated_at.isoformat(),    # Fecha/hora en formato ISO 8601
            },
            status=200,  # Código HTTP 200 (OK)
        )
    # Captura la excepción cuando la orden no existe en la base de datos
    except Order.DoesNotExist:
        # Retorna error 400 indicando que la orden no fue encontrada
        return HttpResponseBadRequest("order not found")
    # Captura cualquier otra excepción no prevista
    except Exception as e:
        # Retorna error 400 con el mensaje de la excepción
        return HttpResponseBadRequest(str(e))