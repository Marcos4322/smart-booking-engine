
import uuid
from django.db.models.signals import post_save
from django.dispatch import receiver
from usuarios.models import MyUser
from billing.models import Cliente


# UD6.5 - Señal para crear un cliente al crear un usuario
@receiver(post_save, sender=MyUser)
def crear_cliente(sender, instance, created, **kwargs):
    if created:
        # Creamos el cliente utilizando los datos disponibles del usuario.

        # Generamos un identificador provisional que no exista en la BD.
        while True:
            identificador = f"P-{uuid.uuid4().hex[:18]}"
            if not Cliente.objects.filter(nif=identificador).exists():
                break

        Cliente.objects.create(
            nombre=instance.email.split('@')[0],
            apellidos="",
            nif=identificador,
            email=instance.email
        )
