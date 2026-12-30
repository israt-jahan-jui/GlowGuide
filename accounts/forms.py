
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import UserProfile


class RegistrationForm(UserCreationForm):

    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'password1',
            'password2'
        ]


class ProfileForm(forms.ModelForm):

    class Meta:
        model = UserProfile

        fields = [
            'skin_type',
            'skin_concern',
            'hair_type',
            'hair_concern',
            'scalp_type',
            'hair_porosity',
            'country',
            'city',
            'preferred_currency',
            'monthly_budget',
            'latitude',
            'longitude',
        ]

        widgets = {
            'skin_type': forms.Select(attrs={
                'class': 'form-select'
            }),
            'skin_concern': forms.Select(attrs={
                'class': 'form-select'
            }),
            'hair_type': forms.Select(attrs={
                'class': 'form-select'
            }),
            'hair_concern': forms.Select(attrs={
                'class': 'form-select'
            }),
            'scalp_type': forms.Select(attrs={
                'class': 'form-select'
            }),
            'hair_porosity': forms.Select(attrs={
                'class': 'form-select'
            }),
            'country': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your country'
            }),
            'city': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your city'
            }),
            'preferred_currency': forms.Select(attrs={
                'class': 'form-select'
            }),
            'monthly_budget': forms.Select(attrs={
                'class': 'form-select'
            }),
            'latitude': forms.HiddenInput(),
            'longitude': forms.HiddenInput(),
        }
