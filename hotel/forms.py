from django import forms
from .models import Booking, Room, HousekeepingLog, Payment

class BookingForm(forms.ModelForm):
    payment_method = forms.ChoiceField(choices=Payment.METHOD_CHOICES, required=True, initial='CARD')

    class Meta:
        model = Booking
        fields = ('room', 'check_in_date', 'check_out_date', 'num_guests', 'special_requests')
        widgets = {
            'check_in_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'check_out_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'num_guests': forms.NumberInput(attrs={'min': 1, 'class': 'form-control'}),
            'special_requests': forms.Textarea(attrs={'rows': 3, 'class': 'form-control', 'placeholder': 'Any special requests?'}),
        }


class RoomForm(forms.ModelForm):
    class Meta:
        model = Room
        fields = ('room_number', 'category', 'status', 'floor')


class HousekeepingForm(forms.ModelForm):
    class Meta:
        model = HousekeepingLog
        fields = ('clean_status', 'housekeeper', 'notes')
