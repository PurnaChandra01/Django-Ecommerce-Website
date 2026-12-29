from django.shortcuts import render
from products.models import Product,Review,Wishlist
from products.forms import ReviewForm
from django.db.models import Q,Avg,Count
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages

# Create your views here.

def product_list(request):
    search_query = request.GET.get('search')
    category = request.GET.get('category')

    products = Product.objects.all()

    if search_query:
        products = products.filter(
            Q(name__icontains = search_query) |
            Q(description__icontains = search_query)
        )

    if category:
        products = products.filter(category=category)
    
    categories = Product.objects.values_list('category',flat=True).distinct()


    paginator = Paginator(products, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    query_params = request.GET.copy()
    query_params.pop('page', None)

    context = {
        'products' : page_obj,
        'page_obj' : page_obj,
        'search_query' : search_query,
        'categories' : categories,
        'selected_category': category,
        'query_params' : query_params.urlencode()
    }

    return render(request,'product_list.html',context)


# Product detail view
def product_detail(request,product_id):
    product = Product.objects.get(id=product_id)

    reviews = product.reviews.all().order_by('created_at')

    average_rating = reviews.aggregate(
        Avg('rating')
    )['rating__avg']

    total_reviews = reviews.count()

    return render(request,'product_detail.html',{
        'product' : product,
        'reviews' : reviews,
        'average_rating' : average_rating,
        'total_reviews' : total_reviews
    })


@login_required
def add_review(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    existing_review = Review.objects.filter(
        product=product,
        user=request.user
    ).first()

    if existing_review:
        messages.warning(request, 'You have already reviewed this product.')
        return redirect('product_detail', product_id=product.id)

    if request.method == 'POST':
        form = ReviewForm(request.POST)

        if form.is_valid():
            review = form.save(commit=False)
            review.product = product
            review.user = request.user
            review.save()

            messages.success(request, 'Yor review was submitted successfully!')
            return redirect('product_detail', product_id=product.id)

    else:
        form = ReviewForm()

    return render(request, 'add_review.html', {
        'form': form,
        'product': product
    })


@login_required
def edit_review(request, review_id):
    review = get_object_or_404(
        Review,
        id=review_id,
        user=request.user
    )

    if request.method == 'POST':
        form = ReviewForm(request.POST, instance=review)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Your review was updated successfully!'
            )
            return redirect(
                'product_detail',
                product_id=review.product.id
            )
    else:
        form = ReviewForm(instance=review)

    return render(request, 'edit_review.html', {
        'form': form,
        'review': review,
        'product': review.product
    })


@login_required
def delete_review(request, review_id):
    review =  get_object_or_404(
        Review,
        id=review_id,
        user=request.user
    )

    product_id = review.product.id

    if request.method == 'POST':
        review.delete()
        messages.success(
            request,
            'Your review was deleted successfully!'
        )
        return redirect('product_detail', product_id=product_id)
    return redirect('product_detail', product_id=product_id)


@login_required
def add_to_wishlist(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    wishlist_item, created = Wishlist.objects.get_or_create(
        user=request.user,
        product=product
    )

    if created:
        messages.success(request, 'Product added to your wishlist!')
    else:
        messages.warning(request, 'Product is already in your wishlist.')

    return redirect('product_detail', product_id=product.id)


@login_required
def view_wishlist(request):
    wishlist_items = Wishlist.objects.filter(user=request.user).select_related('product')

    return render(request, 'wishlist.html',{
        'wishlist_items' : wishlist_items
    })



@login_required
def remove_from_wishlist(request, wishlist_id):
    wishlist_item = get_object_or_404(
        Wishlist,
        id=wishlist_id,
        user=request.user
    )

    if request.method == 'POST':
        wishlist_item.delete()
        messages.success(request, 'Product removed from your wishlist!')

    return redirect('view_wishlist')



@login_required
def user_profile(request):
    if request.method == 'POST':
        request.user.first_name = request.POST.get('first_name')
        request.user.last_name = request.POST.get('last_name')
        request.user.email = request.POST.get('email')

        request.user.save()

        messages.success(
            request,
            'Profile updated successfully!'
        )

        return redirect('user_profile')

    return render(request, 'profile.html')