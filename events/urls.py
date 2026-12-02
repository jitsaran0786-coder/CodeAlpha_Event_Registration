from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('events/', views.event_list, name='event_list'),
    path('events/<int:event_id>/', views.event_detail, name='event_detail'),
    path('register/', views.register_event, name='register_event'),
    path('registrations/', views.user_registrations, name='user_registrations'),
    path('cancel-registration/<int:registration_id>/', views.cancel_registration, name='cancel_registration'),
]