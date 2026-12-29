
from django.urls import path
from cart.views import add_to_cart,view_cart,remove_from_cart,update_quantity,checkout,register,order_history
from django.contrib.auth import views as auth_views




urlpatterns = [
    path('add/<int:product_id>/', add_to_cart, name='add_to_cart'),
    path('view_cart/',view_cart,name='view_cart'),
    path('remove/<int:product_id>/',remove_from_cart,name='remove_from_cart'),
    path('update/<int:product_id>/',update_quantity,name='update_quantity'),
    path('checkout/',checkout,name='checkout'),

    path('register/',register,name='register'),
    path('login/',auth_views.LoginView.as_view(template_name='login.html'),name='login'),
    path('logout/',auth_views.LogoutView.as_view(next_page='product_list'),name='logout'),
    path('my_orders/',order_history,name='order_history'),
]
