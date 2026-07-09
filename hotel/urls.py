from django.urls import path
from . import views

urlpatterns = [
    path('rooms/', views.room_list, name='room_list'),
    path('rooms/book/<int:room_id>/', views.book_room, name='book_room'),
    path('bookings/<int:booking_id>/', views.booking_detail, name='booking_detail'),
    path('bookings/<int:booking_id>/payment/', views.process_payment, name='process_payment'),
    path('bookings/<int:booking_id>/check-in/', views.check_in_guest, name='check_in'),
    path('bookings/<int:booking_id>/check-out/', views.check_out_guest, name='check_out'),
    path('housekeeping/', views.housekeeping_list, name='housekeeping_list'),
    path('search/', views.ota_search, name='ota_search'),
    path('property/<int:property_id>/', views.property_detail, name='property_detail'),
]
