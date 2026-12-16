from django.apps import AppConfig


class UsuariosConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'usuarios'

    # UD6.5 - Cargar las señales al iniciar la aplicación
    def ready(self):
        import usuarios.signals