from django.shortcuts import render
from bookings.models import Service

def home_view(request):
    """Главная страница"""
    # Получаем популярные услуги для отображения на главной
    popular_services = Service.objects.filter(is_active=True)[:3]
    return render(request, 'index.html', {'popular_services': popular_services})