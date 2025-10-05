from django.core.management.base import BaseCommand
from orders.models import Order
from faker import Faker
import random

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        fake = Faker('es_CO')  # Generador de datos falsos en español (Colombia)
        statuses = [s[0] for s in Order.STATUS_CHOICES]
        cities = ["Cúcuta", "Bogotá", "Medellín", "Bucaramanga", "Cali", "Cartagena"]

        # Genera 100 órdenes simuladas 
        for i in range(1, 101):
            ref_code = f"ORD-{i:04d}"
            order, created = Order.objects.get_or_create(
                ref=ref_code,
                defaults={
                    "status": random.choice(statuses),
                    "city": random.choice(cities),
                    "client_name": fake.name(),
                },
            )

            if created:
                self.stdout.write(self.style.SUCCESS(f"Orden creada: {ref_code}"))
            else:
                self.stdout.write(f"Orden existente: {ref_code}, omitida")

        self.stdout.write(self.style.SUCCESS("Base de datos poblada exitosamente con órdenes de ejemplo."))