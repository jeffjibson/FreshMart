
from django import forms
from .models import Product


class ProductForm(forms.ModelForm):

    class Meta:
        model = Product

        fields = [
            'name',
            'barcode',
            'supplier',
            'description',
            'price',
            'cost_price',
            'quantity',
            'expiry_date',
        ]

        widgets = {
            'expiry_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
        }
