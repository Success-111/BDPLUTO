# plutowears/forms.py
from django import forms
from .models import ContactMessage

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'name': 'name',
                'required': True,
                'placeholder': 'Your name',
                'style': 'width:100%; padding:12px; margin:8px 0 15px; border-radius:6px; border:1px solid #ccc;'
            }),
            'email': forms.EmailInput(attrs={
                'name': 'email',
                'required': True,
                'placeholder': 'your@email.com',
                'style': 'width:100%; padding:12px; margin:8px 0 15px; border-radius:6px; border:1px solid #ccc;'
            }),
            'message': forms.Textarea(attrs={
                'name': 'message',
                'required': True,
                'rows': 5,
                'placeholder': 'Write your message...',
                'style': 'width:100%; padding:12px; margin:8px 0 20px; border-radius:6px; border:1px solid #ccc;'
            }),
        }
