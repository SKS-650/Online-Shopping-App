from django.urls import path, include
from . import views

app_name = 'orders'

urlpatterns = [
    path('checkout/', views.checkout_view, name='checkout'),
    path('my-orders/', views.order_list_view, name='order_list'),
    path('my-orders/<str:order_number>/', views.order_detail_view, name='order_detail'),
    path('my-orders/<str:order_number>/cancel/', views.cancel_order_view, name='cancel_order'),
    # Expose the admin dashboard under /orders/admin-dashboard/
    path('admin-dashboard/', include('admin_dashboard.urls', namespace='admin_dashboard')),
]