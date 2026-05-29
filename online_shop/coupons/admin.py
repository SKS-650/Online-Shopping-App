from django.contrib import admin
from django.utils import timezone
from .models import Coupon


@admin.register(Coupon)
class CouponAdmin(admin.ModelAdmin):
    list_display = ('code', 'get_discount_display', 'is_active', 'get_validity_status', 'used_count', 'max_uses', 'minimum_order')
    list_filter = ('discount_type', 'is_active', 'valid_from', 'valid_to')
    search_fields = ('code',)
    readonly_fields = ('used_count',)
    
    fieldsets = (
        ('Coupon Information', {
            'fields': ('code', 'discount_type', 'discount_value')
        }),
        ('Restrictions', {
            'fields': ('minimum_order', 'max_uses', 'used_count')
        }),
        ('Validity Period', {
            'fields': ('is_active', 'valid_from', 'valid_to')
        }),
    )
    
    def get_discount_display(self, obj):
        """Display discount in a readable format"""
        if obj.discount_type == 'percent':
            return f"{obj.discount_value}% OFF"
        return f"Rs. {obj.discount_value} OFF"
    get_discount_display.short_description = 'Discount'
    
    def get_validity_status(self, obj):
        """Display coupon validity status"""
        if not obj.is_active:
            return "❌ Inactive"
        now = timezone.now()
        if obj.used_count >= obj.max_uses:
            return "🚫 Usage Limit Reached"
        if obj.valid_from > now:
            return "⏳ Not Started"
        if obj.valid_to < now:
            return "⏰ Expired"
        return "✅ Valid"
    get_validity_status.short_description = 'Status'
    
    actions = ['activate_coupons', 'deactivate_coupons']
    
    def activate_coupons(self, request, queryset):
        """Admin action to activate selected coupons"""
        updated = queryset.update(is_active=True)
        self.message_user(request, f'{updated} coupon(s) activated.')
    activate_coupons.short_description = 'Activate selected coupons'
    
    def deactivate_coupons(self, request, queryset):
        """Admin action to deactivate selected coupons"""
        updated = queryset.update(is_active=False)
        self.message_user(request, f'{updated} coupon(s) deactivated.')
    deactivate_coupons.short_description = 'Deactivate selected coupons'
