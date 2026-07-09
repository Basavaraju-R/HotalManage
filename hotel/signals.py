from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Booking, Room, HousekeepingLog

@receiver(post_save, sender=Booking)
def update_room_status_on_booking_save(sender, instance, **kwargs):
    room = instance.room
    if instance.status == 'CHECKED_IN':
        room.status = 'OCCUPIED'
        room.save()
    elif instance.status == 'CHECKED_OUT':
        room.status = 'AVAILABLE'
        room.save()
        # Log to housekeeping to clean the room
        HousekeepingLog.objects.create(room=room, clean_status='DIRTY', notes="Guest checked out. Clean required.")
    elif instance.status == 'CANCELLED':
        room.status = 'AVAILABLE'
        room.save()
