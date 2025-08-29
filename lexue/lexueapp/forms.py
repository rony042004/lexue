from django import forms
from .models import Payment

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = [
            'cardholder_name',
            'card_number',
            'expiry_date',
            'cvv',
            'billing_address',
            'email',
        ]
        widgets = {
            'expiry_date': forms.DateInput(attrs={'type': 'month'}),
        }
