# Создаем файлы для приложения services

# 1. __init__.py - пустой
with open('services/__init__.py', 'w') as f:
    pass

# 2. apps.py
with open('services/apps.py', 'w', encoding='utf-8') as f:
    f.write('''from django.apps import AppConfig

class ServicesConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'services'
''')

# 3. models.py
with open('services/models.py', 'w', encoding='utf-8') as f:
    f.write('''from django.db import models
from accounts.models import BaseModel

class TestModel(BaseModel):
    name = models.CharField(max_length=100)
    
    class Meta:
        db_table = 'test_models'
    
    def __str__(self):
        return self.name
''')

# 4. admin.py
with open('services/admin.py', 'w', encoding='utf-8') as f:
    f.write('''from django.contrib import admin
from .models import TestModel

admin.site.register(TestModel)
''')

# 5. views.py
with open('services/views.py', 'w', encoding='utf-8') as f:
    f.write('''from django.shortcuts import render
''')

print("Файлы services успешно созданы!")