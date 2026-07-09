from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing_page, name='landing'),
    path('dashboard/', views.executive_dashboard, name='core_dashboard'),
    path('settings/', views.update_settings, name='update_settings'),
]
