from django.contrib import admin
from products.models import Product,Review,Wishlist

# Register your models here.

admin.site.register(Product)
admin.site.register(Review)
admin.site.register(Wishlist)


