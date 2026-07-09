from rest_framework import serializers
from .models import RoomCategory, Room, Booking, Payment, HousekeepingLog

class RoomCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomCategory
        fields = '__all__'


class RoomSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    
    class Meta:
        model = Room
        fields = ('id', 'room_number', 'category', 'category_name', 'status', 'floor')


class BookingSerializer(serializers.ModelSerializer):
    guest_username = serializers.CharField(source='guest.username', read_only=True)
    room_details = RoomSerializer(source='room', read_only=True)

    class Meta:
        model = Booking
        fields = ('id', 'guest', 'guest_username', 'room', 'room_details', 'check_in_date', 'check_out_date', 'total_price', 'status', 'created_at')


class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = '__all__'


class HousekeepingLogSerializer(serializers.ModelSerializer):
    room_number = serializers.CharField(source='room.room_number', read_only=True)
    housekeeper_name = serializers.CharField(source='housekeeper.username', read_only=True)

    class Meta:
        model = HousekeepingLog
        fields = ('id', 'room', 'room_number', 'housekeeper', 'housekeeper_name', 'clean_status', 'updated_at', 'notes')
