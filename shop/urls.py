from django.urls import path
from . import views


urlpatterns = [

    path('', views.home, name='home'),

    path(
        'cart/',
        views.cart,
        name='cart'
    ),

    path(
        'checkout/',
        views.checkout,
        name='checkout'
    ),

    path(
        'order-success/',
        views.order_success,
        name='order_success'
    ),

    path(
        'login/',
        views.login_view,
        name='login'
    ),

    path(
        'signup/',
        views.signup,
        name='signup'
    ),

    path(
        'logout/',
        views.logout_view,
        name='logout'
    ),

    path(
        'orders/',
        views.orders,
        name='orders'
    ),

    path(
        'add-to-cart/<int:product_id>/',
        views.add_to_cart,
        name='add_to_cart'
    ),

    path(
        'increase/<int:product_id>/',
        views.increase_quantity,
        name='increase_quantity'
    ),

    path(
        'decrease/<int:product_id>/',
        views.decrease_quantity,
        name='decrease_quantity'
    ),
    path(
    'order/<int:order_id>/',
    views.order_detail,
    name='order_detail'
),
]