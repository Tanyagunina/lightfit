from django.contrib import admin
from django.http import HttpResponse
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill
from .models import ServiceCategory, Service, Booking
import datetime

# Функция экспорта в Excel
def export_to_excel(modeladmin, request, queryset, fields=None):
    """Экспорт выбранных записей в Excel с возможностью выбора полей"""
    wb = Workbook()
    ws = wb.active
    ws.title = f"{modeladmin.model._meta.model_name}_export"
    
    # Если поля не указаны, используем все поля модели
    if fields is None:
        fields = [field.name for field in modeladmin.model._meta.fields]
    
    # Заголовки
    headers = []
    for field in fields:
        # Получаем verbose_name поля
        try:
            model_field = modeladmin.model._meta.get_field(field)
            headers.append(model_field.verbose_name)
        except:
            headers.append(field)
    
    # Добавляем заголовки
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill(start_color="E67E22", end_color="E67E22", fill_type="solid")
        cell.alignment = Alignment(horizontal="center")
    
    # Данные
    for row_idx, obj in enumerate(queryset, 2):
        for col_idx, field in enumerate(fields, 1):
            value = getattr(obj, field)
            if value is None:
                value = ''
            elif isinstance(value, datetime.date):
                value = value.strftime('%d.%m.%Y')
            elif isinstance(value, datetime.datetime):
                value = value.strftime('%d.%m.%Y %H:%M')
            elif isinstance(value, bool):
                value = 'Да' if value else 'Нет'
            ws.cell(row=row_idx, column=col_idx, value=str(value))
    
    # Автонастройка ширины колонок
    for col in ws.columns:
        max_length = 0
        column = col[0].column_letter
        for cell in col:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column].width = adjusted_width
    
    # Создаем HTTP-ответ
    filename = f"{modeladmin.model._meta.model_name}_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = f'attachment; filename={filename}'
    wb.save(response)
    return response

export_to_excel.short_description = "Экспортировать выбранные записи в Excel"

# Кастомный админ для категорий
@admin.register(ServiceCategory)
class ServiceCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('name', 'description')
    actions = [export_to_excel]
    
    def get_actions(self, request):
        actions = super().get_actions(request)
        # Добавляем действие для экспорта с выбором полей
        actions['export_with_fields'] = (self.export_with_fields, 'export_with_fields', 'Экспорт с выбором полей')
        return actions
    
    def export_with_fields(self, request, queryset):
        """Экспорт с выбором полей"""
        # Здесь можно реализовать выбор полей через GET параметры
        fields = ['id', 'name', 'description', 'icon', 'is_active', 'created_at', 'updated_at']
        return export_to_excel(self, request, queryset, fields=fields)
    export_with_fields.short_description = "Экспортировать с выбором полей"

# Кастомный админ для услуг
@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'duration', 'is_active', 'created_at')
    list_filter = ('category', 'is_active', 'created_at')
    search_fields = ('name', 'description')
    list_editable = ('price', 'duration', 'is_active')
    actions = [export_to_excel]
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'category', 'description')
        }),
        ('Цена и время', {
            'fields': ('price', 'duration')
        }),
        ('Дополнительно', {
            'fields': ('image', 'is_active')
        }),
    )

# Кастомный админ для бронирований
@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('user', 'service', 'booking_date', 'booking_time', 'status', 'created_at')
    list_filter = ('status', 'booking_date', 'service')
    search_fields = ('user__username', 'service__name', 'comment')
    list_editable = ('status',)
    actions = [export_to_excel]
    
    fieldsets = (
        ('Информация о бронировании', {
            'fields': ('user', 'service', 'booking_date', 'booking_time')
        }),
        ('Статус и комментарий', {
            'fields': ('status', 'comment')
        }),
    )
    
    # Фильтр по датам
    date_hierarchy = 'booking_date'