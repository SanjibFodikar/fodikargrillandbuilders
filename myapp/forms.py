from django import forms

from contact.models import ContactForm

from studentadmin.models import formExercise

# class StudentForm(forms.ModelForm):
#     class Meta:
#         model = Student
#         fields = ['name', 'email', 'age']
#         widgets = {
#             'name': forms.TextInput(attrs={'placeholder': 'Enter name'}),
#             'email': forms.EmailInput(attrs={'placeholder': 'Enter email'}),
#             'age': forms.NumberInput(attrs={'placeholder': 'Enter age'}),
#         }





class UserForm(forms.ModelForm):
    class Meta:
        model = ContactForm
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Enter name',
                'class': 'form-control'
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'Enter email',
                'class': 'form-control'
            }),
            'subject': forms.TextInput(attrs={
                'placeholder': 'Enter subject',
                'class': 'form-control'
            }),
            'message': forms.Textarea(attrs={
                'placeholder': 'Enter message',
                'class': 'form-control',
                'rows': 4
            }),
        }


class formUser(forms.ModelForm):
    class Meta:
        model = formExercise
        fields = ['name', 'email']
        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Enter Name',
                'class': 'form-control',
                'required': True
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'Enter email',
                'class': 'form-control',
                'required': True
            }),
        }

    
