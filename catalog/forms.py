from django import forms
from .models import Listing

class ListingForm(forms.ModelForm):
    class Meta:
        model = Listing
        fields = [
            'title',
            'category',
            'price',
            'condition',
            'storage',
            'ram',
            'product_image',
            'description',
        ]