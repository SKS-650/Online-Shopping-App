from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string
from django.core.mail import EmailMultiAlternatives
from .models import Order, OrderItem
from cart.models import Cart, CartItem
from users.models import Address
from coupons.models import Coupon
from decimal import Decimal
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Sum
from products.models import Product

@login_required
def checkout_view(request):
    cart = Cart.objects.filter(user=request.user).first()
    if not cart or not cart.items.exists():
        messages.warning(request, 'Your cart is empty.')
        return redirect('cart:cart_detail')

    addresses = Address.objects.filter(user=request.user)

    if request.method == 'POST':
        address_id = request.POST.get('address_id')
        coupon_code = request.POST.get('coupon_code', '').strip()
        notes = request.POST.get('notes', '')

        address = get_object_or_404(Address, id=address_id, user=request.user)

        subtotal = cart.total_price
        discount_amount = Decimal('0.00')
        coupon = None

        # Use cart coupon if available
        if cart.coupon:
            coupon = cart.coupon
            if coupon.is_valid():
                discount_amount = coupon.get_discount_amount(subtotal)
            else:
                messages.warning(request, 'Applied coupon is no longer valid.')
                coupon = None
        
        # Also check for coupon code submitted in checkout form
        if not coupon and coupon_code:
            try:
                coupon = Coupon.objects.get(code__iexact=coupon_code, is_active=True)
                if coupon.is_valid():
                    discount_amount = coupon.get_discount_amount(subtotal)
                else:
                    messages.error(request, 'Coupon is expired or invalid.')
                    coupon_code = ''
            except Coupon.DoesNotExist:
                messages.error(request, 'Coupon not found.')
                coupon_code = ''

        shipping_cost = Decimal('100.00')  # flat Rs. 100 shipping
        total = subtotal - discount_amount + shipping_cost

        order = Order.objects.create(
            user=request.user,
            shipping_address=address,
            subtotal=subtotal,
            discount_amount=discount_amount,
            shipping_cost=shipping_cost,
            total_amount=total,
            coupon=coupon,
            coupon_code=coupon.code if coupon else coupon_code,
            notes=notes,
        )

        for item in cart.items.all():
            OrderItem.objects.create(
                order=order,
                product=item.product,
                variant=item.variant,
                product_name=item.product.name,
                quantity=item.quantity,
                price=item.product.discounted_price,
            )
            # Reduce stock
            item.product.stock -= item.quantity
            item.product.save()

        # Send order confirmation email (best-effort, HTML)
        try:
            subject = f"ShopNepal - Order Confirmation #{order.order_number}"
            context = {
                'user': request.user,
                'order': order,
                'items': order.items.all(),
                'site_name': 'ShopNepal',
            }
            text_content = render_to_string('emails/order_confirmation.txt', context)
            html_content = render_to_string('emails/order_confirmation.html', context)

            msg = EmailMultiAlternatives(subject, text_content, settings.DEFAULT_FROM_EMAIL, [request.user.email])
            msg.attach_alternative(html_content, "text/html")
            msg.send(fail_silently=True)
        except Exception:
            # Don't block checkout for email errors; log if needed
            pass

        if coupon:
            coupon.used_count += 1
            coupon.save()

        cart.items.all().delete()
        cart.coupon = None
        cart.save()

        return redirect('payments:initiate', order_id=order.id)

    return render(request, 'orders/checkout.html', {
        'cart': cart,
        'addresses': addresses,
    })


@login_required
def order_list_view(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'orders/order_list.html', {'orders': orders})


@login_required
def order_detail_view(request, order_number):
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    return render(request, 'orders/order_detail.html', {'order': order})


@login_required
def cancel_order_view(request, order_number):
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    if order.status in ['pending', 'confirmed']:
        order.status = 'cancelled'
        order.save()
        # Restore stock
        for item in order.items.all():
            if item.product:
                item.product.stock += item.quantity
                item.product.save()
        messages.success(request, 'Order cancelled successfully.')
    else:
        messages.error(request, 'This order cannot be cancelled.')
    return redirect('orders:order_detail', order_number=order_number)


@staff_member_required
def admin_dashboard_view(request):
    # Basic admin dashboard with sales and stock stats
    total_orders = Order.objects.count()
    total_revenue = Order.objects.aggregate(total=Sum('total_amount'))['total'] or 0
    recent_orders = Order.objects.order_by('-created_at')[:10]
    low_stock_products = Product.objects.filter(stock__lt=5).order_by('stock')[:10]
    top_products = OrderItem.objects.values('product__id', 'product_name')\
        .annotate(sold=Sum('quantity')).order_by('-sold')[:10]

    return render(request, 'orders/admin_dashboard.html', {
        'total_orders': total_orders,
        'total_revenue': total_revenue,
        'recent_orders': recent_orders,
        'low_stock_products': low_stock_products,
        'top_products': top_products,
    })