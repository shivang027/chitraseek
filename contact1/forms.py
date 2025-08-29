from django import forms
from .models import ContactMessage

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['full_name', 'email', 'message']
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'input-field',
                'placeholder': 'Full name',
                'required': True,
            }),
            'email': forms.EmailInput(attrs={
                'class': 'input-field',
                'placeholder': 'Email address',
                'required': True,
            }),
            'message': forms.Textarea(attrs={
                'class': 'input-field message-field',
                'placeholder': 'Not more than 200 words',
                'maxlength': '200',
                'required': True,
            }),
        }
