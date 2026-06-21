from django.urls import path
from . import views

app_name = 'bookings'

urlpatterns = [
    # Страницы
    path('', views.service_list, name='service_list'),
    path('<int:service_id>/', views.service_detail, name='service_detail'),
    path('create/<int:service_id>/', views.booking_create, name='booking_create'),
    path('my/', views.my_bookings, name='my_bookings'),
    path('cancel/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),
    
    # API
    path('api/services/', views.api_services, name='api_services'),
    path('api/services/<int:service_id>/', views.api_service_detail, name='api_service_detail'),
    path('api/categories/', views.api_categories, name='api_categories'),
    path('api/bookings/', views.api_my_bookings, name='api_my_bookings'),
    path('api/create-booking/', views.api_create_booking, name='api_create_booking'),
]