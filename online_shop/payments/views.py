from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
from django.conf import settings
from .models import Payment
from orders.models import Order
import base64
import json
import requests

ESEWA_URL = "https://rc-epay.esewa.com.np/api/epay/main/v2/form"  # test URL
ESEWA_SECRET = "8gBm/:&EnhH.1/q"  # test secret key
ESEWA_PRODUCT_CODE = "EPAYTEST"

# PhonePe integration settings (dummy/test values)
PHONEPE_URL = "https://sandbox.phonepe.com/api/pg/v1/payment"  # example sandbox
PHONEPE_MERCHANT_ID = "MERCHANT123"  # placeholder
PHONEPE_SALT = "S@ltValue"  # placeholder

@login_required
def initiate_payment_view(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    payment_method = request.POST.get('payment_method', 'esewa') if request.method == 'POST' else 'esewa'

    if request.method == 'POST':
        payment_method = request.POST.get('payment_method')

        if payment_method == 'cod':
            # use get_or_create to avoid duplicate payment records
            payment, created = Payment.objects.get_or_create(
                order=order,
                defaults={
                    'gateway': 'cod',
                    'status': 'pending',
                    'amount': order.total_amount,
                }
            )
            # if record already existed but with different gateway, update it
            if not created and payment.gateway != 'cod':
                payment.gateway = 'cod'
                payment.status = 'pending'
                payment.amount = order.total_amount
                payment.transaction_id = ''
                payment.save()

            order.status = 'confirmed'
            order.save()
            messages.success(request, 'Order placed! Pay when delivered.')
            return redirect('orders:order_detail', order_number=order.order_number)
        elif payment_method == 'esewa':
            # redirect to eSewa form
            return redirect('payments:esewa', order_id=order.id)
        elif payment_method == 'phonepe':
            # redirect to phonepe payment form
            return redirect('payments:phonepe', order_id=order.id)
        else:
            messages.error(request, 'Please select a valid payment method.')
            return redirect('payments:initiate', order_id=order.id)

    return render(request, 'payments/initiate.html', {'order': order})


@login_required
def esewa_payment_view(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    payment, _ = Payment.objects.get_or_create(
        order=order,
        defaults={'gateway': 'esewa', 'amount': order.total_amount}
    )

    success_url = request.build_absolute_uri(f'/payments/esewa/success/')
    failure_url = request.build_absolute_uri(f'/payments/esewa/failure/')

    context = {
        'order': order,
        'payment': payment,
        'esewa_url': ESEWA_URL,
        'product_code': ESEWA_PRODUCT_CODE,
        'success_url': success_url,
        'failure_url': failure_url,
    }
    return render(request, 'payments/esewa_form.html', context)

@login_required
def phonepe_payment_view(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    payment, _ = Payment.objects.get_or_create(
        order=order,
        defaults={'gateway': 'phonepe', 'amount': order.total_amount}
    )

    success_url = request.build_absolute_uri(f'/payments/phonepe/success/')
    failure_url = request.build_absolute_uri(f'/payments/phonepe/failure/')

    context = {
        'order': order,
        'payment': payment,
        'phonepe_url': PHONEPE_URL,
        'merchant_id': PHONEPE_MERCHANT_ID,
        'success_url': success_url,
        'failure_url': failure_url,
    }
    return render(request, 'payments/phonepe_form.html', context)


@csrf_exempt
def esewa_success_view(request):
    if request.method == 'GET':
        data = request.GET.get('data', '')
        try:
            decoded = base64.b64decode(data).decode('utf-8')
            response_data = json.loads(decoded)
            transaction_uuid = response_data.get('transaction_uuid', '')
            order_number = transaction_uuid.split('-')[0] if transaction_uuid else ''
            order = Order.objects.get(order_number=order_number)
            payment = Payment.objects.get(order=order)
            payment.status = 'completed'
            payment.transaction_id = response_data.get('transaction_code', '')
            payment.save()
            order.status = 'confirmed'
            order.save()
            messages.success(request, 'Payment successful! Your order is confirmed.')
            return redirect('orders:order_detail', order_number=order.order_number)
        except Exception as e:
            messages.error(request, 'Payment verification failed.')
            return redirect('products:home')

@csrf_exempt
def phonepe_success_view(request):
    # mimic similar data handling since test environment not live
    if request.method == 'GET':
        data = request.GET.get('data', '')
        try:
            decoded = base64.b64decode(data).decode('utf-8')
            response_data = json.loads(decoded)
            order_number = response_data.get('order_number', '')
            order = Order.objects.get(order_number=order_number)
            payment = Payment.objects.get(order=order)
            payment.status = 'completed'
            payment.transaction_id = response_data.get('transaction_id', '')
            payment.save()
            order.status = 'confirmed'
            order.save()
            messages.success(request, 'PhonePe payment successful! Your order is confirmed.')
            return redirect('orders:order_detail', order_number=order.order_number)
        except Exception:
            messages.error(request, 'Payment verification failed.')
            return redirect('products:home')


def esewa_failure_view(request):
    messages.error(request, 'Payment failed or was cancelled.')
    return redirect('products:home')


def phonepe_failure_view(request):
    messages.error(request, 'PhonePe payment failed or was cancelled.')
    return redirect('products:home')

def esewa_failure_view(request):
    messages.error(request, 'Payment failed or was cancelled.')
    return redirect('products:home')