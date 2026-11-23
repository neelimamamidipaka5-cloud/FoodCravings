
from django import forms
from .models import Restaurant


class RestaurantRegistrationForm(forms.ModelForm):

    class Meta:
        model = Restaurant

        fields = [
            "restaurant_name",
            "owner_name",
            "phone_number",
            "address",
            "description",
        ]

        widgets = {
            "restaurant_name": forms.TextInput(attrs={
                "placeholder": "Enter your restaurant name"
            }),

            "owner_name": forms.TextInput(attrs={
                "placeholder": "Enter owner's full name"
            }),

            "phone_number": forms.TextInput(attrs={
                "placeholder": "Enter contact number"
            }),

            "address": forms.Textarea(attrs={
                "placeholder": "Enter complete restaurant address",
                "rows": 3
            }),

            "description": forms.Textarea(attrs={
                "placeholder": "Tell customers about your restaurant",
                "rows": 4
            }),
        }

from django.contrib.auth.forms import UserCreationForm
from accounts.models import User


class OwnerSignUpForm(UserCreationForm):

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

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = User.Role.OWNER

        if commit:
            user.save()

        return user
