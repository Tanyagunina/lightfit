from rest_framework import serializers
from .models import Service, ServiceCategory, Booking

class ServiceCategorySerializer(serializers.ModelSerializer):
    """Сериализатор для категории услуг"""
    class Meta:
        model = ServiceCategory
        fields = ['id', 'name', 'description', 'icon', 'is_active']

class ServiceSerializer(serializers.ModelSerializer):
    """Сериализатор для услуги"""
    category_name = serializers.CharField(source='category.name', read_only=True)
    
    class Meta:
        model = Service
        fields = ['id', 'name', 'description', 'price', 'duration', 
                  'category', 'category_name', 'image', 'is_active']

class BookingSerializer(serializers.ModelSerializer):
    """Сериализатор для бронирования"""
    user_name = serializers.CharField(source='user.username', read_only=True)
    service_name = serializers.CharField(source='service.name', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    
    class Meta:
        model = Booking
        fields = ['id', 'user', 'user_name', 'service', 'service_name', 
                  'booking_date', 'booking_time', 'status', 'status_display', 
                  'comment', 'created_at']