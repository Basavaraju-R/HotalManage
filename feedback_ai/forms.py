from django import forms
from .models import GuestFeedback

class GuestFeedbackForm(forms.ModelForm):
    class Meta:
        model = GuestFeedback
        fields = ('feedback_text', 'rating')
        widgets = {
            'feedback_text': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Tell us about your experience...'}),
            'rating': forms.Select(choices=[(i, f"{i} Stars") for i in range(1, 6)]),
        }
