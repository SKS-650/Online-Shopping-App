from django import forms
from .models import Coupon
from django.utils import timezone


class CouponForm(forms.Form):
    code = forms.CharField(
        max_length=50,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your coupon code',
            'autocomplete': 'off'
        })
    )

    def clean_code(self):
        code = self.cleaned_data.get('code', '').strip().upper()
        if not code:
            raise forms.ValidationError('Coupon code is required.')
        return code

    def get_coupon(self):
        """Get and validate the coupon"""
        code = self.cleaned_data.get('code')
        try:
            coupon = Coupon.objects.get(code__iexact=code)
            if not coupon.is_active:
                raise forms.ValidationError('This coupon is no longer active.')
            now = timezone.now()
            if coupon.valid_from > now:
                raise forms.ValidationError('This coupon is not yet valid.')
            if coupon.valid_to < now:
                raise forms.ValidationError('This coupon has expired.')
            if coupon.used_count >= coupon.max_uses:
                raise forms.ValidationError('This coupon has reached its usage limit.')
            return coupon
        except Coupon.DoesNotExist:
            raise forms.ValidationError('Invalid coupon code.')
