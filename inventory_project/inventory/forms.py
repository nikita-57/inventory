from django import forms
from .models import InventoryItem

class InventoryItemForm(forms.ModelForm):
    class Meta:
        model = InventoryItem
        fields = '__all__'
        widgets = {
            'purchase_date': forms.TextInput(attrs={'class': 'datepicker'}),
        }
