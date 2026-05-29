from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Count, Sum
from django.utils import timezone
from datetime import timedelta
import json
from django.utils.formats import number_format

from orders.models import Order
from products.models import Product
from coupons.models import Coupon


@staff_member_required
def dashboard_view(request):
    # Basic aggregated metrics
    total_orders = Order.objects.count()
    total_revenue = Order.objects.aggregate(total=Sum('total_amount'))['total'] or 0
    pending_orders = Order.objects.filter(status='pending').count()
    confirmed_orders = Order.objects.filter(status='confirmed').count()

    # Orders per day for last 7 days
    today = timezone.now().date()
    labels = []
    data = []
    for i in range(6, -1, -1):
        day = today - timedelta(days=i)
        labels.append(day.strftime('%b %d'))
        count = Order.objects.filter(created_at__date=day).count()
        data.append(count)

    # Top products by quantity ordered
    top_products = Product.objects.annotate(total_sold=Sum('orderitem__quantity')).order_by('-total_sold')[:6]

    # Coupon usage
    coupons = Coupon.objects.annotate(uses=Count('used_count')).order_by('-used_count')[:6]

    # JSON-encode chart values so template JS receives valid arrays
    context = {
        'total_orders': total_orders,
        'total_revenue': number_format(total_revenue, 2),
        'pending_orders': pending_orders,
        'confirmed_orders': confirmed_orders,
        'chart_labels': json.dumps(labels),
        'chart_data': json.dumps(data),
        'top_products': top_products,
        'coupons': coupons,
    }
    return render(request, 'admin_dashboard/dashboard.html', context)
