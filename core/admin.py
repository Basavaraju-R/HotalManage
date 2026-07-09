from django.contrib import admin
from .models import TenantSettings, SystemLog

admin.site.register(TenantSettings)
admin.site.register(SystemLog)
