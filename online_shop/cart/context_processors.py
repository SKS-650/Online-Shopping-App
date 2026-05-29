from .models import Cart

def cart_count(request):
    count = 0
    try:
        if request.user.is_authenticated:
            cart = Cart.objects.get(user=request.user)
        else:
            if request.session.session_key:
                cart = Cart.objects.get(session_key=request.session.session_key)
            else:
                return {'cart_count': 0}
        count = cart.total_items
    except Cart.DoesNotExist:
        pass
    return {'cart_count': count}