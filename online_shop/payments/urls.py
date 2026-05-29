from django.urls import path
from . import views

app_name = 'payments'

urlpatterns = [
    path('initiate/<int:order_id>/', views.initiate_payment_view, name='initiate'),
    path('esewa/<int:order_id>/', views.esewa_payment_view, name='esewa'),
    path('esewa/success/', views.esewa_success_view, name='esewa_success'),
    path('esewa/failure/', views.esewa_failure_view, name='esewa_failure'),
    path('phonepe/<int:order_id>/', views.phonepe_payment_view, name='phonepe'),
    path('phonepe/success/', views.phonepe_success_view, name='phonepe_success'),
    path('phonepe/failure/', views.phonepe_failure_view, name='phonepe_failure'),
]