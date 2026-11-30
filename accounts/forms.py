from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import SellerProfile
from django import forms

class CreateSeller(UserCreationForm):
    class Meta:
        model = User
        fields = ["username"]


class ProfileForm(forms.ModelForm):
    class Meta:
        model = SellerProfile
        fields = ['phone', 'location', 'telegram_acc']
