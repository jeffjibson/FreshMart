
from django import forms
from .models import Inventory


class InventoryForm(forms.ModelForm):

    class Meta:
        model = Inventory

        fields = [
            'quantity_in_stock',
            'reorder_level',
        ]

        widgets = {
            'quantity_in_stock': forms.NumberInput(
                attrs={'min': 0}
            ),
            'reorder_level': forms.NumberInput(
                attrs={'min': 0}
            ),
        }
