from django import forms

class CouponForm(forms.Form):
    code = forms.CharField(
        max_length=50,
        label="Enter Coupon Code",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder' : 'Enter Coupon Code'
        })
    )