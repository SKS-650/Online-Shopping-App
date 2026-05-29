from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# Customize admin site
admin.site.site_header = "ShopNepal - Online Shopping App"
admin.site.site_title = "ShopNepal Admin"
admin.site.index_title = "Welcome to ShopNepal Admin Dashboard"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('allauth.urls')),
    path('', include('products.urls', namespace='products')),
    path('users/', include('users.urls', namespace='users')),
    path('cart/', include('cart.urls', namespace='cart')),
    path('orders/', include('orders.urls', namespace='orders')),
    path('payments/', include('payments.urls', namespace='payments')),
    path('wishlist/', include('wishlist.urls', namespace='wishlist')),
    path('coupons/', include('coupons.urls', namespace='coupons')),
    path('admin-dashboard/', include('admin_dashboard.urls', namespace='admin_dashboard')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)