from django.db import models
from django.contrib.auth.models import User

class Company(models.Model):
    name = models.CharField(max_length=150, verbose_name="Nombre de la Empresa")
    address = models.CharField(max_length=255, blank=True, null=True, verbose_name="Dirección")
    website = models.URLField(blank=True, null=True, verbose_name="Sitio Web")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de creación")

    class Meta:
        verbose_name = "Empresa"
        verbose_name_plural = "Empresas"
        ordering = ['name']

    def __str__(self):
        return self.name


class Client(models.Model):
    name = models.CharField(max_length=100, verbose_name="Nombre del Cliente")
    email = models.EmailField(unique=True, verbose_name="Correo Electrónico")
    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name="Teléfono")
    company = models.ForeignKey(
        Company, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name="clients",
        verbose_name="Empresa"
    )
    assigned_to = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name="clients",
        verbose_name="Comercial Asignado"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de registro")

    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} ({self.email})"


class Interaction(models.Model):
    INTERACTION_TYPES = [
        ('CALL', 'Llamada Telefónica'),
        ('EMAIL', 'Correo Electrónico'),
        ('MEETING', 'Reunión Presencial/Virtual'),
        ('NOTE', 'Nota Interna'),
    ]

    client = models.ForeignKey(
        Client, 
        on_delete=models.CASCADE, 
        related_name="interactions",
        verbose_name="Cliente"
    )
    user = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL, 
        null=True, 
        verbose_name="Registrado por"
    )
    interaction_type = models.CharField(
        max_length=10, 
        choices=INTERACTION_TYPES, 
        default='CALL',
        verbose_name="Tipo de Interacción"
    )
    notes = models.TextField(verbose_name="Notas/Detalles")
    date = models.DateTimeField(auto_now_add=True, verbose_name="Fecha y Hora")

    class Meta:
        verbose_name = "Interacción"
        verbose_name_plural = "Interacciones"
        ordering = ['-date']

    def __str__(self):
        return f"{self.get_interaction_type_display()} con {self.client.name} - {self.date.strftime('%d/%m/%Y')}"