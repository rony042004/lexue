from django.apps import AppConfig


class LexueappConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'lexueapp'

def ready(self):
    import lexueapp.signals

