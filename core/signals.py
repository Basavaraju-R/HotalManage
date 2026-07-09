from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import TenantSettings, SystemLog

@receiver(post_save, sender=TenantSettings)
def log_tenant_settings_change(sender, instance, created, **kwargs):
    action = "initialized" if created else "updated"
    SystemLog.objects.create(
        log_level='INFO',
        message=f"Tenant configuration '{instance.hotel_name}' was {action}.",
        source='TenantSettings'
    )
