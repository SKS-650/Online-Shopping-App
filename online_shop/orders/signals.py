from django.db.models.signals import pre_save, post_save
from django.dispatch import receiver
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.conf import settings
from .models import Order

@receiver(pre_save, sender=Order)
def capture_old_status(sender, instance, **kwargs):
    if instance.pk:
        try:
            old = Order.objects.get(pk=instance.pk)
            instance._old_status = old.status
        except Order.DoesNotExist:
            instance._old_status = None

@receiver(post_save, sender=Order)
def send_status_change_email(sender, instance, created, **kwargs):
    # Only send when status actually changed (and not during creation)
    if created:
        return
    old = getattr(instance, '_old_status', None)
    if old is None or old == instance.status:
        return

    try:
        subject = f"ShopNepal - Order #{instance.order_number} status updated"
        context = {
            'user': instance.user,
            'order': instance,
            'old_status': old,
            'new_status': instance.status,
            'site_name': 'ShopNepal',
        }
        text_content = render_to_string('emails/order_status_update.txt', context)
        html_content = render_to_string('emails/order_status_update.html', context)

        msg = EmailMultiAlternatives(subject, text_content, settings.DEFAULT_FROM_EMAIL, [instance.user.email])
        msg.attach_alternative(html_content, 'text/html')
        msg.send(fail_silently=True)
    except Exception:
        pass
