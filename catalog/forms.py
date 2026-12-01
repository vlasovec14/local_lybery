from datetime import date, timedelta
from django import forms
from django.core.exceptions import ValidationError


class RenewBookForm(forms.Form):
    renewal_date = forms.DateField(
        label='Новая дата возврата',
        help_text='Введите дату от сегодняшнего дня до 4 недель вперёд',
        widget=forms.DateInput(attrs={'type': 'date'}),
    )

    def clean_renewal_date(self):
        data = self.cleaned_data['renewal_date']

        if data < date.today():
            raise ValidationError(
                'Дата возврата не может быть в прошлом.'
            )

        if data > date.today() + timedelta(weeks=4):
            raise ValidationError(
                'Нельзя продлить книгу более чем на 4 недели.'
            )

        return data