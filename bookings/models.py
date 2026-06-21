from django.db import models
from django.conf import settings
from accounts.models import BaseModel

class ServiceCategory(BaseModel):
    """Категория услуг"""
    name = models.CharField(max_length=100, verbose_name="Название")
    description = models.TextField(blank=True, verbose_name="Описание")
    icon = models.CharField(max_length=50, blank=True, verbose_name="Иконка")
    is_active = models.BooleanField(default=True, verbose_name="Активна")
    
    class Meta:
        db_table = 'service_categories'
        verbose_name = 'Категория услуги'
        verbose_name_plural = 'Категории услуг'
    
    def __str__(self):
        return self.name

class Service(BaseModel):
    """Услуга"""
    category = models.ForeignKey(
        ServiceCategory, 
        on_delete=models.CASCADE, 
        related_name='services',
        verbose_name="Категория"
    )
    name = models.CharField(max_length=200, verbose_name="Название")
    description = models.TextField(verbose_name="Описание")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    duration = models.IntegerField(verbose_name="Длительность (мин)")
    image = models.ImageField(upload_to='services/', blank=True, null=True, verbose_name="Изображение")
    is_active = models.BooleanField(default=True, verbose_name="Активна")
    
    class Meta:
        db_table = 'services'
        verbose_name = 'Услуга'
        verbose_name_plural = 'Услуги'
    
    def __str__(self):
        return f"{self.name} - {self.price} руб."

class Booking(BaseModel):
    """Бронирование услуги"""
    STATUS_CHOICES = [
        ('pending', 'Ожидает подтверждения'),
        ('confirmed', 'Подтверждено'),
        ('completed', 'Выполнено'),
        ('cancelled', 'Отменено'),
    ]
    
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE,
        related_name='bookings',
        verbose_name="Пользователь"
    )
    service = models.ForeignKey(
        Service, 
        on_delete=models.CASCADE,
        related_name='bookings',
        verbose_name="Услуга"
    )
    booking_date = models.DateField(verbose_name="Дата бронирования")
    booking_time = models.TimeField(verbose_name="Время бронирования")
    status = models.CharField(
        max_length=20, 
        choices=STATUS_CHOICES, 
        default='pending',
        verbose_name="Статус"
    )
    comment = models.TextField(blank=True, verbose_name="Комментарий")
    
    class Meta:
        db_table = 'bookings'
        verbose_name = 'Бронирование'
        verbose_name_plural = 'Бронирования'
        ordering = ['-booking_date', '-booking_time']
    
    def __str__(self):
        return f"{self.user.username} - {self.service.name} - {self.booking_date}"