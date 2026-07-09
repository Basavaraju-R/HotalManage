from django.db import models
from django.conf import settings

class Property(models.Model):
    TYPE_CHOICES = (
        ('HOTEL', 'Hotel'),
        ('VILLA', 'Villa'),
        ('APARTMENT', 'Apartment'),
        ('RESORT', 'Resort'),
    )
    name = models.CharField(max_length=200)
    property_type = models.CharField(max_length=50, choices=TYPE_CHOICES, default='HOTEL')
    description = models.TextField(blank=True, null=True)
    city = models.CharField(max_length=100)
    address = models.TextField()
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='properties', null=True, blank=True)
    image_url = models.URLField(blank=True, null=True, help_text="Image URL for OTA listing")
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} ({self.get_property_type_display()})"

class RoomCategory(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='categories', null=True, blank=True)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    base_rate = models.DecimalField(max_digits=10, decimal_places=2)
    max_occupancy = models.PositiveIntegerField(default=2)

    def __str__(self):
        return self.name


class Room(models.Model):
    STATUS_CHOICES = (
        ('AVAILABLE', 'Available'),
        ('BOOKED', 'Booked'),
        ('OCCUPIED', 'Occupied'),
        ('MAINTENANCE', 'Under Maintenance'),
    )
    
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='rooms', null=True, blank=True)
    room_number = models.CharField(max_length=10) # Removed unique=True globally since room_number should be unique per property instead
    category = models.ForeignKey(RoomCategory, on_delete=models.CASCADE, related_name='rooms')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='AVAILABLE')
    floor = models.IntegerField(default=1)
    kitchen_location = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        prop_name = self.property.name if self.property else "Global"
        return f"{prop_name} - Room {self.room_number} ({self.category.name})"


class Booking(models.Model):
    STATUS_CHOICES = (
        ('PENDING', 'Pending'),
        ('AWAITING_PAYMENT', 'Awaiting Payment'),
        ('CONFIRMED', 'Confirmed'),
        ('CHECKED_IN', 'Checked In'),
        ('CHECKED_OUT', 'Checked Out'),
        ('CANCELLED', 'Cancelled'),
    )

    guest = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='bookings')
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='bookings')
    check_in_date = models.DateField()
    check_out_date = models.DateField()
    num_guests = models.PositiveIntegerField(default=1)
    special_requests = models.TextField(blank=True, null=True)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Booking {self.id} - Room {self.room.room_number} for {self.guest.username}"


class Payment(models.Model):
    METHOD_CHOICES = (
        ('SCANNER', 'Scanner'),
    )
    
    STATUS_CHOICES = (
        ('PENDING', 'Pending'),
        ('COMPLETED', 'Completed'),
        ('FAILED', 'Failed'),
    )

    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name='payments')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=20, choices=METHOD_CHOICES, default='SCANNER')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    date_paid = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payment {self.id} - {self.status} ({self.amount})"


class HousekeepingLog(models.Model):
    STATUS_CHOICES = (
        ('DIRTY', 'Dirty'),
        ('CLEANING', 'Cleaning'),
        ('CLEAN', 'Clean'),
    )

    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='housekeeping_logs')
    housekeeper = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    clean_status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='DIRTY')
    updated_at = models.DateTimeField(auto_now=True)
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Room {self.room.room_number} - {self.clean_status}"
