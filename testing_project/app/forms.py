from django import forms
from django.core.exceptions import ValidationError
from .models import Contact, Assignment
from django.contrib.auth import get_user_model


User = get_user_model()


class RegisterForm(forms.ModelForm):

    first_name = forms.CharField(
        widget=forms.TextInput(
            attrs={
                'placeholder': 'First Name'
            }
        )
    )

    last_name = forms.CharField(
        widget=forms.TextInput(
            attrs={
                'placeholder': 'Last Name'
            }
        )
    )

    email = forms.EmailField(
        widget=forms.EmailInput(
            attrs={
                'placeholder': 'Email Address'
            }
        )
    )

    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                'placeholder': 'Password'
            }
        )
    )

    password_confirm = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                'placeholder': 'Confirm Password'
            }
        )
    )

    class Meta:

        model = User

        fields = [
            'first_name',
            'last_name',
            'email',
            'password',
            'password_confirm'
        ]

    def clean(self):

        cleaned_data = super().clean()

        password = cleaned_data.get('password')

        password_confirm = cleaned_data.get('password_confirm')

        if password != password_confirm:

            raise ValidationError("Passwords do not match")

        return cleaned_data


class ContactForm(forms.ModelForm):

    class Meta:

        model = Contact

        fields = [
            'name',
            'email',
            'message'
        ]

        widgets = {

            'name': forms.TextInput(attrs={
                'placeholder': 'Enter Your Name'
            }),

            'email': forms.EmailInput(attrs={
                'placeholder': 'Enter Your Email'
            }),

            'message': forms.Textarea(attrs={
                'placeholder': 'Write Your Message',
                'rows': 6
            }),

        }


class AssignmentForm(forms.ModelForm):

    class Meta:

        model = Assignment

        fields = ['file']
