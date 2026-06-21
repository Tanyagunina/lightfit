from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q  # Для сложных запросов
from django.core.paginator import Paginator  # Для пагинации
from .models import Service, ServiceCategory, Booking
from .forms import BookingForm
import datetime

def service_list(request):
    """Список услуг с поиском и фильтрацией"""
    # Получаем параметры из GET-запроса
    search_query = request.GET.get('search', '')
    category_id = request.GET.get('category', '')
    sort_by = request.GET.get('sort', 'name')
    min_price = request.GET.get('min_price', '')
    max_price = request.GET.get('max_price', '')
    
    # Базовый запрос - только активные услуги
    services = Service.objects.filter(is_active=True)
    
    # Поиск по названию или описанию (защита от XSS)
    if search_query:
        services = services.filter(
            Q(name__icontains=search_query) | 
            Q(description__icontains=search_query)
        )
    
    # Фильтрация по категории
    if category_id:
        services = services.filter(category_id=category_id)
    
    # Фильтрация по цене
    if min_price:
        services = services.filter(price__gte=min_price)
    if max_price:
        services = services.filter(price__lte=max_price)
    
    # Сортировка
    if sort_by == 'price_asc':
        services = services.order_by('price')
    elif sort_by == 'price_desc':
        services = services.order_by('-price')
    elif sort_by == 'duration':
        services = services.order_by('duration')
    else:
        services = services.order_by('name')
    
    # Пагинация (по 6 услуг на страницу)
    paginator = Paginator(services, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Получаем все категории для фильтра
    categories = ServiceCategory.objects.filter(is_active=True)
    
    context = {
        'services': page_obj,
        'categories': categories,
        'search_query': search_query,
        'selected_category': category_id,
        'sort_by': sort_by,
        'min_price': min_price,
        'max_price': max_price,
    }
    return render(request, 'bookings/service_list.html', context)

def service_detail(request, service_id):
    """Детали услуги"""
    service = get_object_or_404(Service, id=service_id, is_active=True)
    return render(request, 'bookings/service_detail.html', {'service': service})

@login_required
def booking_create(request, service_id):
    """Создание бронирования"""
    service = get_object_or_404(Service, id=service_id, is_active=True)
    
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.service = service
            booking.save()
            messages.success(request, f'Запись на "{service.name}" успешно создана!')
            return redirect('my_bookings')
    else:
        form = BookingForm()
    
    return render(request, 'bookings/booking_create.html', {
        'form': form,
        'service': service
    })

@login_required
def my_bookings(request):
    """Мои бронирования"""
    bookings = Booking.objects.filter(user=request.user).order_by('-booking_date', '-booking_time')
    return render(request, 'bookings/my_bookings.html', {'bookings': bookings})

@login_required
def cancel_booking(request, booking_id):
    """Отмена бронирования"""
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    
    if booking.status in ['pending', 'confirmed']:
        booking.status = 'cancelled'
        booking.save()
        messages.success(request, 'Бронирование отменено.')
    else:
        messages.error(request, 'Невозможно отменить это бронирование.')
    
    return redirect('my_bookings')
# ============ REST API ============
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import ServiceSerializer, BookingSerializer, ServiceCategorySerializer

@api_view(['GET'])
def api_services(request):
    """API: Получить список всех услуг"""
    services = Service.objects.filter(is_active=True)
    serializer = ServiceSerializer(services, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def api_service_detail(request, service_id):
    """API: Получить детали услуги"""
    try:
        service = Service.objects.get(id=service_id, is_active=True)
        serializer = ServiceSerializer(service)
        return Response(serializer.data)
    except Service.DoesNotExist:
        return Response({'error': 'Услуга не найдена'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['GET'])
def api_categories(request):
    """API: Получить список категорий"""
    categories = ServiceCategory.objects.filter(is_active=True)
    serializer = ServiceCategorySerializer(categories, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def api_my_bookings(request):
    """API: Получить бронирования текущего пользователя"""
    if not request.user.is_authenticated:
        return Response({'error': 'Требуется авторизация'}, status=status.HTTP_401_UNAUTHORIZED)
    
    bookings = Booking.objects.filter(user=request.user)
    serializer = BookingSerializer(bookings, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def api_create_booking(request):
    """API: Создать бронирование"""
    if not request.user.is_authenticated:
        return Response({'error': 'Требуется авторизация'}, status=status.HTTP_401_UNAUTHORIZED)
    
    data = request.data
    try:
        service = Service.objects.get(id=data.get('service_id'), is_active=True)
        booking = Booking.objects.create(
            user=request.user,
            service=service,
            booking_date=data.get('booking_date'),
            booking_time=data.get('booking_time'),
            comment=data.get('comment', '')
        )
        serializer = BookingSerializer(booking)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    except Service.DoesNotExist:
        return Response({'error': 'Услуга не найдена'}, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)