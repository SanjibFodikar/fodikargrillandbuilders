from django import forms
from Business.models import ContactForm

class UserForm(forms.ModelForm):
    class Meta:
        model = ContactForm
        fields = ['username', 'email', 'phone_number', 'message']

        labels = {
            'username': 'Name',
            'email': 'Email',
            'phone_number': 'Mobile No',
            'message': 'Message',
        }

        widgets = {
            'username': forms.TextInput(attrs={
                'placeholder': 'Enter name → আপনার নাম লিখুন',
                'class': 'form-control'
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'Enter email → আপনার ইমেইল লিখুন',
                'class': 'form-control'
            }),
            'phone_number': forms.TextInput(attrs={
                'placeholder': 'Enter mobile number → মোবাইল নাম্বার লিখুন',
                'class': 'form-control'
            }),
            'message': forms.Textarea(attrs={
                'placeholder': 'Enter message → আপনার বার্তা লিখুন',
                'class': 'form-control',
                'rows': 4
            }),
        }
