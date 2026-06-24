from django.test import TestCase
from django.contrib.auth import get_user_model
from datetime import date, time
from bookings.models import ServiceCategory, Service, Booking

User = get_user_model()

class ServiceCategoryModelTest(TestCase):
    def test_category_creation(self):
        category = ServiceCategory.objects.create(
            name='Фитнес',
            is_active=True
        )
        self.assertEqual(category.name, 'Фитнес')
        self.assertTrue(category.is_active)
    
    def test_category_str(self):
        category = ServiceCategory.objects.create(name='Фитнес')
        self.assertEqual(str(category), 'Фитнес')

class ServiceModelTest(TestCase):
    def setUp(self):
        self.category = ServiceCategory.objects.create(name='Фитнес')
        self.service = Service.objects.create(
            category=self.category,
            name='Тренировка',
            price=1500,
            duration=60,
            is_active=True
        )
    
    def test_service_creation(self):
        self.assertEqual(self.service.name, 'Тренировка')
        self.assertEqual(float(self.service.price), 1500.0)
        self.assertEqual(self.service.duration, 60)
    
    def test_service_str(self):
        # Исправлено: убрали .00
        self.assertEqual(str(self.service), 'Тренировка - 1500 руб.')
    
    def test_category_relation(self):
        services = self.category.services.all()
        self.assertEqual(services.count(), 1)
        self.assertEqual(services[0], self.service)

class BookingModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='pass')
        self.category = ServiceCategory.objects.create(name='Фитнес')
        self.service = Service.objects.create(
            category=self.category,
            name='Тренировка',
            price=1500,
            duration=60
        )
        self.booking = Booking.objects.create(
            user=self.user,
            service=self.service,
            booking_date=date(2026, 7, 1),
            booking_time=time(10, 0),
            status='pending',
            comment='Тест'
        )
    
    def test_booking_creation(self):
        self.assertEqual(self.booking.user.username, 'testuser')
        self.assertEqual(self.booking.service.name, 'Тренировка')
        self.assertEqual(self.booking.status, 'pending')
        self.assertEqual(self.booking.comment, 'Тест')
    
    def test_booking_str(self):
        expected = "testuser - Тренировка - 2026-07-01"
        self.assertEqual(str(self.booking), expected)