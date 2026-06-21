from django import forms
from .models import Booking
import datetime

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ('booking_date', 'booking_time', 'comment')
        widgets = {
            'booking_date': forms.DateInput(
                attrs={'type': 'date', 'min': datetime.date.today().isoformat()}
            ),
            'booking_time': forms.TimeInput(attrs={'type': 'time'}),
            'comment': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Дополнительные пожелания...'}),
        }
    
    def clean_booking_date(self):
        booking_date = self.cleaned_data.get('booking_date')
        if booking_date < datetime.date.today():
            raise forms.ValidationError('Дата не может быть в прошлом.')
        return booking_date