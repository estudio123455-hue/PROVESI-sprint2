#!/usr/bin/env python
"""Utilidad de línea de comandos de Django para tareas administrativas."""
# Importa el módulo os para interactuar con el sistema operativo
import os
# Importa el módulo sys para acceder a argumentos de línea de comandos
import sys


# Función principal que ejecuta comandos administrativos de Django
def main():
    """Ejecuta tareas administrativas de Django."""
    # Establece la variable de entorno DJANGO_SETTINGS_MODULE
    # Esto le dice a Django qué archivo de configuración usar
    # Si ya está definida, no la sobrescribe (setdefault)
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'wms.settings')
    
    # Bloque try para manejar errores de importación
    try:
        # Importa la función que ejecuta comandos de Django desde la línea de comandos
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        # Si Django no está instalado o no se puede importar, lanza un error descriptivo
        raise ImportError(
            "No se pudo importar Django. ¿Estás seguro de que está instalado y "
            "disponible en tu variable de entorno PYTHONPATH? ¿Olvidaste "
            "activar el entorno virtual?"
        ) from exc
    
    # Ejecuta el comando de Django pasado como argumento
    # sys.argv contiene los argumentos de línea de comandos
    # Ejemplo: ['manage.py', 'runserver'] -> ejecuta el servidor de desarrollo
    execute_from_command_line(sys.argv)


# Punto de entrada del script
# Se ejecuta solo cuando el archivo se ejecuta directamente (no cuando se importa)
if __name__ == '__main__':
    # Llama a la función main para iniciar el proceso
    main()
