import re
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import Http404
from django.shortcuts import get_object_or_404, render

from cart.models import Cart, CartItem
from cart.views import _get_cart_id
from category.models import Category
from store.models import Product

# Create your views here.
def store (request, category_slug=None):
    """
    Function to render the store page with products.
    If a category slug is provided, it filters products by that category.
    """
    if category_slug:
        categories = get_object_or_404(Category, slug=category_slug)
        print(categories)
        products = Product.objects.filter(category__slug=category_slug, is_active=True)
    else:
        products = Product.objects.all().filter(is_active=True)
    
    # Get current cart and cart items
    cart_id = _get_cart_id(request)
    try:
        cart = Cart.objects.get(cart_id=cart_id)
        cart_items = CartItem.objects.filter(cart=cart, is_active=True)
        # Get list of product IDs that are in cart
        cart_product_ids = [item.product.id for item in cart_items]
    except Cart.DoesNotExist:
        cart_product_ids = []
    
    # Add 'in_cart' flag to each product
    for product in products:
        product.in_cart = product.id in cart_product_ids
        
    paginator = Paginator(products, 2)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)    
    print(paginator.get_page(page_number) )
    print(page_obj)
    print("================")
    print(type (page_obj))
    context = {
        'products': page_obj,
        'page_obj': page_obj,
    }
    print(context.get('products', []))  # Debugging output
    return render(request, 'store/store.html', context)

def product_detail(request, category_slug, product_slug):
    """
    Function to render the product detail page.
    """
    try:
        product = Product.objects.get(slug=product_slug, category__slug=category_slug)
        # cart = Cart.objects.get(cart_id=_get_cart_id(request))
        # cart_items = CartItem.objects.filter(cart=cart, product=product, is_active=True)
        cart_items = CartItem.objects.filter(cart__cart_id=_get_cart_id(request), product=product, is_active=True)

        product.in_cart = cart_items.exists()
    except Exception as e:
        raise Http404("Product not found")

    # Check if product is in current cart
    cart_id = _get_cart_id(request)
    try:
        cart = Cart.objects.get(cart_id=cart_id)
        cart_item = CartItem.objects.filter(cart=cart, product=product, is_active=True).first()
        product.in_cart = cart_item is not None
        product.cart_quantity = cart_item.quantity if cart_item else 0
    except Cart.DoesNotExist:
        product.in_cart = False
        product.cart_quantity = 0

    context = {
        'product': product,
    }   
    return render(request, 'store/product_detail.html', context)


def search(request):
    """
    Function to handle product search.
    """
    query = request.GET.get("keyword", "")
    if query:
        products = Product.objects.filter(
            Q(product_name__icontains=query) | Q(description__icontains=query),
            is_active=True,
        )
    else:
        return store(request, request.GET.get("category_slug", None))

    context = {"products": products, "page_obj": {}}
    print(context.get("products", []))  # Debugging output
    return render(request, "store/store.html", context)
