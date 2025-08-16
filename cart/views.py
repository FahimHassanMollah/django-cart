from decimal import Decimal
from django.conf.locale import ca
from django.shortcuts import redirect, render

from cart.models import Cart, CartItem
from store.models import Product

def _get_cart_id(request):
    cart_id = request.session.session_key
    if not cart_id:
        cart_id = request.session.create()
    return cart_id

# Create your views here.
def cart(request):
    """
    Function to render the cart page.
    """
    try:
        cart = Cart.objects.get(cart_id=_get_cart_id(request))
        cart_items = CartItem.objects.filter(cart=cart, is_active=True)
        total = sum(item.product.price * item.quantity for item in cart_items)  
        quantity = sum(item.quantity for item in cart_items)  
        tax = (total * Decimal('0.15')).quantize(Decimal('0.01')) if total else Decimal('0.00')
        grand_total = (total + tax).quantize(Decimal('0.01'))
    except Cart.DoesNotExist:
        cart_items = []
        total = Decimal('0.00')
        quantity = 0
        tax = Decimal('0.00')
        grand_total = Decimal('0.00')
    context = {
        'cart_items': cart_items,
        'total': total,
        'quantity': quantity,
        'tax': tax,
        'grand_total': grand_total
    }
    print(context)
    return render(request, 'store/cart.html', context)


def add_to_cart(request, product_id):
    product = Product.objects.get(id=product_id)
    cart_id = _get_cart_id(request)
    try:
        cart =  Cart.objects.get(cart_id=cart_id)
    except Cart.DoesNotExist:
        cart = Cart.objects.create(cart_id=cart_id)
        
    try:
        cart_item = CartItem.objects.get(product=product, cart=cart)
        cart_item.quantity += 1 
        cart_item.save()
    except CartItem.DoesNotExist:
        cart_item = CartItem.objects.create(product=product, cart=cart, quantity=1)
        cart_item.save()
    return redirect('cart')  # Redirect to the cart page after adding the item    

def remove_cart(request, cart_item_id):

    cart_item = CartItem.objects.get(id=cart_item_id)
    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
    else:
        cart_item.delete()    
    return redirect('cart') 

def remove_cart_item(request, cart_item_id):
    """
    Function to remove an item from the cart.
    """
    try:
        cart_item = CartItem.objects.get(id=cart_item_id)
        cart_item.delete()
    except CartItem.DoesNotExist:
        pass   
    return redirect('home')