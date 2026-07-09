from django.contrib import admin
from .models import GuestFeedback, AISentimentReport

admin.site.register(GuestFeedback)
admin.site.register(AISentimentReport)
