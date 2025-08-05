

from django import forms
from django.utils.timezone import now
from .models import Member

class MemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = ['first_name', 'last_name','email','joined_date']
        widgets = {
            'joined_date': forms.DateInput(
                attrs={
                    'type': 'date',
                    'value': now().date().isoformat(),  # Pre-fill with today's date
                }
            ),
        }
