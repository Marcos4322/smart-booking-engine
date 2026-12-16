from django.db import models

# Create your models here.


# UD6.4 - Modelo abstracto Persona
class Persona(models.Model):
    nombre = models.CharField(max_length=128)
    apellidos = models.CharField(max_length=256)

    class Meta:
        abstract = True


# UD6.4 - Modelo abstracto Ubicacion
class Ubicacion(models.Model):
    direccion = models.CharField(max_length=256)
    codigo_postal = models.CharField(max_length=5)
    ciudad = models.CharField(max_length=256)

    class Meta:
        abstract = True


# UD6.4 - Modelo abstracto Activo
class Activo(models.Model):
    activo = models.BooleanField(default=True)

    class Meta:
        abstract = True


# UD6.4 - Modelo abstracto Publicado
class Publicado(models.Model):
    publicado = models.BooleanField(default=False)

    class Meta:
        abstract = True


# UD6.4 - Modelo abstracto Valido
class Valido(models.Model):
    valido = models.BooleanField(default=False)

    class Meta:
        abstract = True


# UD6.4 - Modelo abstracto AuditFields
class AuditFields(models.Model):
    create_date = models.DateTimeField(auto_now_add=True)
    update_date = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
