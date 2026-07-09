from .models import Booking, Room
from django.core.exceptions import ValidationError

class BookingService:
    @staticmethod
    def check_room_availability(room, check_in, check_out, exclude_booking_id=None):
        """
        Returns True if the room is available for the given range, False otherwise.
        """
        bookings = Booking.objects.filter(
            room=room,
            check_in_date__lt=check_out,
            check_out_date__gt=check_in
        ).exclude(status='CANCELLED')

        if exclude_booking_id:
            bookings = bookings.exclude(id=exclude_booking_id)

        return not bookings.exists()

    @classmethod
    def create_booking(cls, guest, room, check_in, check_out, num_guests=1, special_requests=''):
        if not cls.check_room_availability(room, check_in, check_out):
            raise ValidationError("Room is already booked for these dates.")
        
        # Calculate total price
        delta = check_out - check_in
        nights = max(delta.days, 1)
        
        nightly_rate = float(room.category.base_rate)
        if num_guests > 4:
            nightly_rate = nightly_rate + (num_guests - 4) * (nightly_rate / 4)
            
        total_price = nightly_rate * nights

        booking = Booking.objects.create(
            guest=guest,
            room=room,
            check_in_date=check_in,
            check_out_date=check_out,
            num_guests=num_guests,
            special_requests=special_requests,
            total_price=total_price,
            status='PENDING'
        )
        return booking
