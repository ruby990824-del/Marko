from django import forms
from .models import ContactMessage

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'w-full p-4 rounded-2xl border-gray-100 bg-gray-50 focus:ring-2 focus:ring-indigo-600 outline-none', 'placeholder': 'Tu nombre'}),
            'email': forms.EmailInput(attrs={'class': 'w-full p-4 rounded-2xl border-gray-100 bg-gray-50 focus:ring-2 focus:ring-indigo-600 outline-none', 'placeholder': 'tu@email.com'}),
            'subject': forms.TextInput(attrs={'class': 'w-full p-4 rounded-2xl border-gray-100 bg-gray-50 focus:ring-2 focus:ring-indigo-600 outline-none', 'placeholder': '¿En qué podemos ayudarte?'}),
            'message': forms.Textarea(attrs={'class': 'w-full p-4 rounded-2xl border-gray-100 bg-gray-50 focus:ring-2 focus:ring-indigo-600 outline-none h-32', 'placeholder': 'Escribe tu mensaje aquí...'}),
        }