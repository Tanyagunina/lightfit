# LightFit - Студия здорового тела

Веб-приложение для фитнес-студии с функцией бронирования услуг.

## 🏋️ Функционал

- Регистрация и авторизация пользователей
- Просмотр услуг с поиском и фильтрацией
- Бронирование услуг
- Личный кабинет с историей записей
- Административная панель
- Экспорт данных в Excel
- REST API
- Адаптивный дизайн

## 🚀 Технологии

- Django 4.2
- PostgreSQL / SQLite
- Bootstrap 5
- Django REST Framework
- Docker

## 📦 Установка

### Через Docker

```bash
docker-compose up -d
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py createsuperuser