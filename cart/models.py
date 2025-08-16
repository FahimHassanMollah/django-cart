from operator import is_
from django.db import models

from store.models import Product

# Create your models here.
class Cart(models.Model):
    """
    Model to represent a shopping cart.
    """
    cart_id = models.CharField(max_length=250, blank=True)  # Unique identifier for the cart
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Cart {self.cart_id} created on {self.created_at}"

class CartItem(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)  
    cart =  models.ForeignKey(Cart, related_name='items', on_delete=models.CASCADE) 
    quantity = models.PositiveIntegerField(default=1)  # Default quantity is 1
    is_active = models.BooleanField(default=True)  # To mark if the item is active in the cart
    
    def __str__(self):
        return f"{self.quantity} of {self.product.product_name} in Cart {self.cart.cart_id}"  
    
    def sub_total(self):
        """
        Calculate the subtotal for this cart item.
        """
        return self.product.price * self.quantity