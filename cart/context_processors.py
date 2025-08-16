from cart.models import Cart, CartItem
from store.views import _get_cart_id

def total_cart_items(request):
    cart_id = _get_cart_id(request)
    try:
        cart = Cart.objects.get(cart_id=cart_id)
        cart_items = CartItem.objects.filter(cart=cart, is_active=True)
        
        quantity = sum(item.quantity for item in cart_items)
        return {'total_cart_items': quantity}
    except Cart.DoesNotExist:
        return {'total_cart_items': 0}
