from django import forms
from .models import WasteEntry

class WasteEntryForm(forms.ModelForm):
    class Meta:
        model = WasteEntry
        fields = ['category', 'amount_kg']
