import os
from pathlib import Path
from django.core.wsgi import get_wsgi_application

# Установите настройки
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'lightfit.settings')

# Создайте приложение
application = get_wsgi_application()