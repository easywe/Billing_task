from django import forms
from django.forms import formset_factory
from .models import Product, Denomination


class BillingForm(forms.Form):
  
    customer_email = forms.EmailField(
        label="Customer Email",
        widget=forms.EmailInput(attrs={
            "class": "form-control",
            "placeholder": "Enter customer email"
        })
    )

    paid_amount = forms.FloatField(
        label="Paid Amount",
        min_value=0,
        widget=forms.NumberInput(attrs={
            "class": "form-control",
            "placeholder": "Enter paid amount"
        })
    )


class ProductItemForm(forms.Form):
  
    product = forms.ModelChoiceField(
        queryset=Product.objects.all(),
        empty_label="Select Product",
        widget=forms.Select(attrs={
            "class": "form-control"
        })
    )

    quantity = forms.IntegerField(
        min_value=1,
        widget=forms.NumberInput(attrs={
            "class": "form-control",
            "placeholder": "Quantity"
        })
    )



ProductItemFormSet = formset_factory(
    ProductItemForm,
    extra=1,
    can_delete=True
)



class DenominationForm(forms.Form):
   
    denomination = forms.ModelChoiceField(
        queryset=Denomination.objects.all(),
        widget=forms.Select(attrs={
            "class": "form-control"
        })
    )

    count = forms.IntegerField(
        min_value=0,
        widget=forms.NumberInput(attrs={
            "class": "form-control",
            "placeholder": "Count"
        })
    )


DenominationFormSet = formset_factory(
    DenominationForm,
    extra=0,
    can_delete=False
)
