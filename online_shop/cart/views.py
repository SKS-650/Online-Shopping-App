from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .models import Cart, CartItem
from products.models import Product, ProductVariant
from coupons.models import Coupon
from coupons.forms import CouponForm

def get_or_create_cart(request):
    if request.user.is_authenticated:
        cart, _ = Cart.objects.get_or_create(user=request.user)
    else:
        if not request.session.session_key:
            request.session.create()
        cart, _ = Cart.objects.get_or_create(session_key=request.session.session_key)
    return cart


def cart_detail_view(request):
    cart = get_or_create_cart(request)
    return render(request, 'cart/cart_detail.html', {'cart': cart})


def add_to_cart_view(request, product_id):
    product = get_object_or_404(Product, id=product_id, is_active=True)
    if not product.in_stock:
        messages.error(request, 'This product is out of stock.')
        return redirect('products:product_detail', slug=product.slug)

    cart = get_or_create_cart(request)
    variant_id = request.POST.get('variant_id')
    variant = None
    if variant_id:
        variant = get_object_or_404(ProductVariant, id=variant_id)

    cart_item, created = CartItem.objects.get_or_create(
        cart=cart, product=product, variant=variant
    )
    if not created:
        cart_item.quantity += 1
        cart_item.save()

    messages.success(request, f'"{product.name}" added to your cart!')
    return redirect('cart:cart_detail')


def update_cart_view(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id)
    quantity = int(request.POST.get('quantity', 1))
    if quantity > 0:
        cart_item.quantity = quantity
        cart_item.save()
    else:
        cart_item.delete()
    return redirect('cart:cart_detail')


def remove_from_cart_view(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id)
    cart_item.delete()
    messages.success(request, 'Item removed from cart.')
    return redirect('cart:cart_detail')


@login_required
def apply_coupon_view(request):
    """Apply coupon code to the user's cart (from cart detail page)"""
    if request.method == 'POST':
        code = request.POST.get('coupon_code', '').strip()
        cart = get_or_create_cart(request)
        
        if not code:
            messages.error(request, 'Please enter a coupon code.')
            return redirect('cart:cart_detail')
        
        try:
            coupon = Coupon.objects.get(code__iexact=code)
            if not coupon.is_valid():
                messages.error(request, 'This coupon is expired or has reached its usage limit.')
            else:
                # Check minimum order
                if cart.total_price < coupon.minimum_order:
                    messages.error(request, f'Minimum order amount of Rs. {coupon.minimum_order} required for this coupon.')
                else:
                    cart.coupon = coupon
                    cart.save()
                    messages.success(request, f'Coupon "{coupon.code}" applied! You save Rs. {cart.discount_amount}')
        except Coupon.DoesNotExist:
            messages.error(request, 'Invalid coupon code.')
    
    return redirect('cart:cart_detail')


@login_required
def remove_coupon_view(request):
    """Remove applied coupon from cart"""
    cart = get_or_create_cart(request)
    if cart.coupon:
        coupon_code = cart.coupon.code
        cart.coupon = None
        cart.save()
        messages.success(request, f'Coupon "{coupon_code}" removed from your cart.')
    return redirect('cart:cart_detail')


def merge_cart(request):
    """Call this after login to merge session cart into user cart."""
    if request.user.is_authenticated and request.session.session_key:
        try:
            session_cart = Cart.objects.get(session_key=request.session.session_key)
            user_cart, _ = Cart.objects.get_or_create(user=request.user)
            for item in session_cart.items.all():
                cart_item, created = CartItem.objects.get_or_create(
                    cart=user_cart,
                    product=item.product,
                    variant=item.variant
                )
                if not created:
                    cart_item.quantity += item.quantity
                    cart_item.save()
            session_cart.delete()
        except Cart.DoesNotExist:
            pass