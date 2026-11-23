
from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import User


class CustomerSignUpForm(UserCreationForm):

    class Meta:
        model = User
        fields = [
            "first_name",
            "last_name",
            "email",
        ]

        widgets = {
            "first_name": forms.TextInput(attrs={
                "placeholder": "Enter your first name"
            }),
            "last_name": forms.TextInput(attrs={
                "placeholder": "Enter your last name"
            }),
            "email": forms.EmailInput(attrs={
                "placeholder": "Enter your email address"
            }),
        }

from django.contrib.auth.forms import AuthenticationForm


class CustomerLoginForm(AuthenticationForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["username"].label = "Email Address"
        self.fields["username"].widget.attrs.update({
            "placeholder": "Enter your email address"
        })

        self.fields["password"].widget.attrs.update({
            "placeholder": "Enter your password"
        })
