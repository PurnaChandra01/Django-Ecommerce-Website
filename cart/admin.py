from django.contrib import admin
from cart.models import Order,OrderItem,Coupon

# Register your models here.

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id','user','customer_name','phone_number','total_price','status','created_at')
    list_filter = ('status','created_at')
    search_fields = ('user__username','customer_name','phone_number')

    readonly_fields = ('created_at',)

    
admin.site.register(OrderItem)
admin.site.register(Coupon)
