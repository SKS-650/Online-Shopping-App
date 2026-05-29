from django.apps import AppConfig


class OrdersConfig(AppConfig):
    name = 'orders'
    def ready(self):
        # import signal handlers
        from . import signals  # noqa
