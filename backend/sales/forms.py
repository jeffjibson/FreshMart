
from django import forms
from .models import Sale, SaleItem


class SaleForm(forms.ModelForm):

    class Meta:
        model = Sale
        fields = [
            'customer',
            'payment_method',
        ]

        widgets = {
            'customer': forms.Select(),
            'payment_method': forms.Select(),
        }


class SaleItemForm(forms.ModelForm):

    class Meta:
        model = SaleItem
        fields = [
            'product',
            'quantity',
        ]

        widgets = {
            'product': forms.Select(),
            'quantity': forms.NumberInput(
                attrs={
                    'min': 1,
                    'placeholder': 'Enter quantity'
                }
            ),
        }
