from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.exceptions import ValidationError
from .models import Room, Booking, Payment, HousekeepingLog, Property
from .forms import BookingForm, HousekeepingForm
from .services import BookingService
import datetime

@login_required
def room_list(request):
    rooms = Room.objects.all().select_related('category', 'property')
    return render(request, 'hotel/room_list.html', {'rooms': rooms})


@login_required
def book_room(request, room_id):
    room = get_object_or_404(Room, pk=room_id)
    # Automatically create booking and redirect to checkout
    check_in = datetime.date.today()
    check_out = datetime.date.today() + datetime.timedelta(days=1)
    
    try:
        booking = BookingService.create_booking(
            request.user, room, check_in, check_out, 
            num_guests=room.category.max_occupancy, special_requests=""
        )
        # Create corresponding payment
        Payment.objects.create(
            booking=booking,
            amount=booking.total_price,
            payment_method='SCANNER',
            status='PENDING'
        )
        messages.info(request, "Please complete your secure payment.")
        return redirect('process_payment', booking_id=booking.id)
    except ValidationError as e:
        messages.error(request, f"Error: {e.message}")
        return redirect('property_detail', property_id=room.property.id)


@login_required
def process_payment(request, booking_id):
    booking = get_object_or_404(Booking, pk=booking_id, guest=request.user)
    if request.method == 'POST':
        action = request.POST.get('action')
        payment = booking.payments.first()
        if action == 'pay':
            if payment:
                payment.status = 'COMPLETED'
                payment.save()
            booking.status = 'CONFIRMED'
            booking.save()
            messages.success(request, "Payment successful! Your booking is now Confirmed.")
        else:
            if payment:
                payment.status = 'FAILED'
                payment.save()
            booking.status = 'CANCELLED'
            booking.save()
            messages.error(request, "Payment failed. Booking has been cancelled.")
        return redirect('booking_detail', booking_id=booking.id)
    return render(request, 'hotel/process_payment.html', {'booking': booking})


@login_required
def booking_detail(request, booking_id):
    booking = get_object_or_404(Booking, pk=booking_id)
    payments = booking.payments.all()
    return render(request, 'hotel/booking_detail.html', {'booking': booking, 'payments': payments})


@login_required
def check_in_guest(request, booking_id):
    booking = get_object_or_404(Booking, pk=booking_id)
    if booking.status == 'CONFIRMED':
        booking.status = 'CHECKED_IN'
        booking.save()
        messages.success(request, f"Guest {booking.guest.username} checked in successfully.")
    else:
        messages.warning(request, "Unable to check in. Check booking status.")
    return redirect('booking_detail', booking_id=booking.id)


@login_required
def check_out_guest(request, booking_id):
    booking = get_object_or_404(Booking, pk=booking_id)
    if booking.status == 'CHECKED_IN':
        booking.status = 'CHECKED_OUT'
        booking.save()
        messages.success(request, f"Guest checked out. Clean request created for room {booking.room.room_number}.")
    else:
        messages.warning(request, "Guest is not checked in.")
    return redirect('booking_detail', booking_id=booking.id)


@login_required
def housekeeping_list(request):
    logs = HousekeepingLog.objects.all().select_related('room', 'housekeeper')
    if request.method == 'POST':
        log_id = request.POST.get('log_id')
        status = request.POST.get('clean_status')
        log = get_object_or_404(HousekeepingLog, pk=log_id)
        log.clean_status = status
        log.housekeeper = request.user
        log.save()
        
        # If clean, set Room available
        if status == 'CLEAN':
            log.room.status = 'AVAILABLE'
            log.room.save()
            
        messages.success(request, f"Housekeeping status for Room {log.room.room_number} updated to {status}.")
        return redirect('housekeeping_list')
        
    return render(request, 'hotel/housekeeping_list.html', {'logs': logs})

@login_required
def ota_search(request):
    properties = Property.objects.all().prefetch_related('categories')
    city = request.GET.get('city')
    prop_type = request.GET.get('type')
    
    if city:
        properties = properties.filter(city__icontains=city)
    if prop_type:
        properties = properties.filter(property_type=prop_type)
        
    # Calculate starting price for each property
    for prop in properties:
        prices = [cat.base_rate for cat in prop.categories.all()]
        prop.starting_price = min(prices) if prices else 0
        
    return render(request, 'hotel/search_results.html', {'properties': properties})

@login_required
def property_detail(request, property_id):
    property_obj = get_object_or_404(Property, pk=property_id)
    # Fetch room categories for this property
    categories = property_obj.categories.all()
    # Find one available room per category to book
    for cat in categories:
        cat.available_room = cat.rooms.filter(status='AVAILABLE').first()
        
    return render(request, 'hotel/property_detail.html', {'property': property_obj, 'categories': categories})
