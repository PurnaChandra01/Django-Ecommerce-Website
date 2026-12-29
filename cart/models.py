from django.db import models
from django.contrib.auth.models import User
from products.models import Product
# Create your models here.

class Order(models.Model):
    STATUS_CHOICES = [
        ('pending','Pending'),
        ('shipped','Shipped'),
        ('delivered','Delivered'),
        ('cancelled','Cancelled'),
    ]


    user =  models.ForeignKey(User,on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    total_price = models.DecimalField(max_digits=10,decimal_places=2)
    is_completed = models.BooleanField(default=False)

    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default='pending')

    customer_name = models.CharField(max_length=100,default='')
    phone_number = models.CharField(max_length=15,default='')
    delivery_address = models.TextField(default='')
    city = models.CharField(max_length=100,default='')
    pincode = models.CharField(max_length=10,default='')
    
    def __str__(self):
        return f"Order{self.id}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order,on_delete=models.CASCADE,related_name='items')
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10,decimal_places=2)

    def __str__(self):
        return self.product.name