from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth import get_user_model
from .models import RoomCategory, Room, Booking
from .services import BookingService
import datetime

User = get_user_model()

class HotelBookingTests(TestCase):
    def setUp(self):
        self.category = RoomCategory.objects.create(
            name='Deluxe Suite',
            base_rate=150.00,
            max_occupancy=2
        )
        self.room = Room.objects.create(
            room_number='101',
            category=self.category,
            floor=1
        )
        self.user = User.objects.create_user(
            username='guest1',
            password='password123',
            role='GUEST'
        )

    def test_booking_creation_and_pricing(self):
        check_in = datetime.date.today()
        check_out = check_in + datetime.timedelta(days=3)
        
        booking = BookingService.create_booking(self.user, self.room, check_in, check_out)
        
        self.assertEqual(booking.room, self.room)
        self.assertEqual(booking.guest, self.user)
        self.assertEqual(booking.total_price, 450.00) # 150 * 3 days

    def test_booking_collision(self):
        check_in = datetime.date.today()
        check_out = check_in + datetime.timedelta(days=3)
        
        # Create first booking
        BookingService.create_booking(self.user, self.room, check_in, check_out)
        
        # Try to create colliding booking
        with self.assertRaises(ValidationError):
            BookingService.create_booking(self.user, self.room, check_in + datetime.timedelta(days=1), check_out + datetime.timedelta(days=1))
