from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Order, Table

@receiver(post_save, sender=Order)
def update_table_status_on_order(sender, instance, **kwargs):
    if instance.table:
        table = instance.table
        if instance.status in ['PENDING', 'PREPARING', 'READY', 'SERVED']:
            table.status = 'OCCUPIED'
            table.save()
        elif instance.status == 'PAID':
            table.status = 'AVAILABLE'
            table.save()
