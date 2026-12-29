"""
URL configuration for EcommerceWebsite project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static

from products.views import product_list,product_detail,add_review,edit_review,delete_review,add_to_wishlist,view_wishlist,remove_from_wishlist,user_profile



urlpatterns = [
    path('admin/', admin.site.urls),
    path('product_list/',product_list,name='product_list'),
    path('product/<int:product_id>/',product_detail,name='product_detail'),
    path('cart/',include('cart.urls')),
    path('product/<int:product_id>/add_review/',add_review,name='add_review'),
    path('review/<int:review_id>/edit/', edit_review, name='edit_review'),
    path('review/<int:review_id>/delete/', delete_review, name='delete_review'),
    path('wishlist/add/<int:product_id>/',add_to_wishlist,name='add_to_wishlist'),
    path('wishlist/', view_wishlist, name='view_wishlist'),
    path('wishlist/remove/<int:wishlist_id>/',remove_from_wishlist,name='remove_from_wishlist'),
    path('profile/', user_profile, name='user_profile'),
] 

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
