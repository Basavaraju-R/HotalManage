from django.apps import AppConfig

class FeedbackAiConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'feedback_ai'

    def ready(self):
        import feedback_ai.signals
