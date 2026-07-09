from django import forms
from .models import TenantSettings

class TenantSettingsForm(forms.ModelForm):
    class Meta:
        model = TenantSettings
        fields = '__all__'
