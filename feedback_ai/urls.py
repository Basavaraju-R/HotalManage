from django.urls import path
from . import views

urlpatterns = [
    path('', views.submit_feedback, name='submit_feedback'),
    path('list/', views.feedback_list, name='feedback_list'),
    path('dashboard/', views.ai_dashboard, name='ai_dashboard'),
]
