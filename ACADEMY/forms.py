from django import forms

from .models import Application
class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['client_name','phone_number','course','comment']