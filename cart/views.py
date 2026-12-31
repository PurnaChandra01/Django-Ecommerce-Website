from django.shortcuts import render,redirect
from products.models import Product
from cart.models import Order,OrderItem,Coupon
from django.contrib.auth.decorators import login_required
from decimal import Decimal
from django.contrib.auth.forms import UserCreationForm
from django.utils import timezone
from django.contrib import messages

# Create your views here.

def add_to_cart(request, product_id):
    product = Product.objects.get(id=product_id)

    cart = request.session.get('cart', {})
    product_id = str(product_id)

    current_quantity = cart.get(product_id, 0)

    if current_quantity >= product.stock:
        return redirect('product_list')

    cart[product_id] = current_quantity + 1

    request.session['cart'] = cart

    return redirect('product_list')

def view_cart(request):
    cart =  request.session.get('cart',{})
    cart_items = []
    total = 0

    for product_id,quantity in cart.items():
        product = Product.objects.get(id=product_id)

        subtotal = product.price * quantity
        total += subtotal

        cart_items.append({
            'product' : product,
            'quantity' : quantity,
            'subtotal' : subtotal
        })

    context = {
        'cart_items' : cart_items,
        'total' : total,
    }
    return render(request,'cart.html',context)


def remove_from_cart(request,product_id):
    cart = request.session.get('cart',{})
    product_id = str(product_id)
    if product_id in cart:
        del cart[product_id]
    request.session['cart'] = cart
    return redirect('view_cart')


def update_quantity(request, product_id):

    cart = request.session.get('cart', {})

    product_id = str(product_id)
    action = request.POST.get('action')

    if product_id in cart:

        if action == 'increase':

            product = Product.objects.get(id=product_id)

            if cart[product_id] < product.stock:
                cart[product_id] += 1

            else:
                messages.warning(
                    request,
                    f'Only {product.stock} units of {product.name} are available.'
                )

        elif action == 'decrease':

            cart[product_id] -= 1

            if cart[product_id] <= 0:
                del cart[product_id]

    request.session['cart'] = cart

    return redirect('view_cart')




@login_required
def checkout(request):

    cart = request.session.get('cart', {})

    if not cart:
        return redirect('view_cart')

    # Display checkout form
    if request.method == 'GET':
        return render(request, 'checkout.html')

    if request.method == 'POST':

        # Check available stock
        for product_id, quantity in cart.items():
            product = Product.objects.get(id=product_id)
        
            if int(quantity) > product.stock:
            
                cart_items = []
                total = Decimal('0.00')
        
                for pid, qty in cart.items():
                    cart_product = Product.objects.get(id=pid)
        
                    cart_items.append({
                        'product': cart_product,
                        'quantity': qty,
                        'subtotal': cart_product.price * qty
                    })
        
                    total += cart_product.price * qty
        
                return render(request, 'cart.html', {
                    'error': f'Order not placed! Only {product.stock} unit(s) of {product.name} are currently available. Please update your cart quantity and try again.',
                    'cart_items': cart_items,
                    'total': total
                })

        # Get delivery details
        customer_name = request.POST.get('customer_name')
        phone_number = request.POST.get('phone_number')
        delivery_address = request.POST.get('delivery_address')
        city = request.POST.get('city')
        pincode = request.POST.get('pincode')

        #validate delivery address
        if not delivery_address.strip() or len(delivery_address.strip()) < 10:
            return render(request, 'checkout.html', {
                'error_message' : "Please enter a valid delivery address (at least 10 characters)."
            })


        #validate city
        if not city.strip() or not city.replace(' ','').isalpha():
            return render(request, 'checkout.html',{
                'error_message' : 'Please enter a valid city name.'
            })

        #validate customer name
        if not customer_name.strip() or not customer_name.replace(' ', '').isalpha():
            return render(request,'checkout.html',{
                'error_message' : 'Please enter a valid customer name.'
            })


        #validate phone number
        if not phone_number.isdigit() or len(phone_number) != 10:
            return render(request, 'checkout.html', {
                'error_message' : 'Please enter a valid 10 digit phone number.'
            })

        #validate PIN code
        if not pincode.isdigit() or len(pincode) != 6:
            return render(request, 'checkout.html', {
                'error_message' : 'Please enter a valid 6 digit PIN code.'
            })


        # Calculate total
        total = Decimal('0.00')

        for product_id, quantity in cart.items():
            product = Product.objects.get(id=product_id)
            total += product.price * quantity

        # Get coupon code
        coupon_code = request.POST.get('coupon_code', '').strip()

        applied_coupon = None
        discount = Decimal('0.00')

        error_message = None

        # Validate coupon
        if coupon_code:
            try:
                applied_coupon = Coupon.objects.get(
                    code__iexact=coupon_code,
                    active=True
                )

                current_time = timezone.now()

                if not (applied_coupon.valid_from <= current_time <= applied_coupon.valid_to):
                    applied_coupon = None
                    error_message = "This coupon has expired or is not yet valid."

                elif total < applied_coupon.minimum_order_amount:
                    error_message = (
                        f"Minimum order amount is ₹{applied_coupon.minimum_order_amount} "
                        f"to use this coupon."
                    )
                    applied_coupon = None

                else:
                    discount = (
                        total * Decimal(applied_coupon.discount_percentage)
                        / Decimal('100')
                    )

            except Coupon.DoesNotExist:
                applied_coupon = None
                error_message = "Invalid coupon code."


        # display coupon error and stop checkout
        if error_message:
            return render(request, 'checkout.html' , {
                'error_message':error_message
            })


        # Calculate final amount
        final_total = total - discount

        # Create order
        order = Order.objects.create(
            user=request.user,
            total_price=final_total,
            coupon=applied_coupon,
            discount_amount=discount,
            customer_name=customer_name,
            phone_number=phone_number,
            delivery_address=delivery_address,
            city=city,
            pincode=pincode
        )

        # Create order items and update stock
        for product_id, quantity in cart.items():
            product = Product.objects.get(id=product_id)

            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=quantity,
                price=product.price
            )

            product.stock -= quantity
            product.save()

        # Clear cart
        request.session['cart'] = {}

        return render(request, 'order_success.html', {
            'order': order
        })

    return redirect('view_cart')


def register(request):

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})


@login_required
def order_history(request):

    orders = Order.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(request,'order_history.html',{'orders': orders})