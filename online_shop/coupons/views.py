from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.shortcuts import render
from django.utils import timezone
from .models import Coupon
from cart.views import get_or_create_cart


def coupon_list_view(request):
    """Display all active and valid coupons"""
    now = timezone.now()
    coupons = Coupon.objects.filter(
        is_active=True,
        valid_from__lte=now,
        valid_to__gte=now
    ).exclude(used_count__gte=Coupon._meta.get_field('max_uses').default).order_by('-valid_to')
    
    return render(request, 'coupons/coupon_list.html', {'coupons': coupons})


@require_POST
def apply_coupon_view(request):
    """Apply coupon code via AJAX"""
    code = request.POST.get('code', '').strip()
    
    if not code:
        return JsonResponse({'success': False, 'message': 'Coupon code is required.'})
    
    try:
        coupon = Coupon.objects.get(code__iexact=code, is_active=True)
        
        if not coupon.is_valid():
            return JsonResponse({
                'success': False,
                'message': 'This coupon has expired or reached its usage limit.'
            })
        
        # If authenticated user, check cart minimum
        if request.user.is_authenticated:
            cart = get_or_create_cart(request)
            if cart.total_price < coupon.minimum_order:
                return JsonResponse({
                    'success': False,
                    'message': f'Minimum order amount of Rs. {coupon.minimum_order} required for this coupon.'
                })
        
        discount = coupon.get_discount_amount(
            get_or_create_cart(request).total_price if request.user.is_authenticated else 0
        )
        
        return JsonResponse({
            'success': True,
            'message': f'Coupon "{coupon.code}" applied successfully!',
            'discount': str(discount),
            'code': coupon.code,
            'discount_type': coupon.discount_type,
            'discount_value': str(coupon.discount_value)
        })
        
    except Coupon.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Invalid coupon code. Please check and try again.'})
    except Exception as e:
        return JsonResponse({'success': False, 'message': 'An error occurred. Please try again.'})