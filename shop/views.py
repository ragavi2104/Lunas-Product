from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib import messages

from .models import Product, Order, OrderItem


def home(request):

    products = Product.objects.all()

    search_query = request.GET.get('search', '')

    if search_query:
        products = products.filter(
            name__icontains=search_query
        )

    return render(request, 'shop/home.html', {
        'products': products,
        'search_query': search_query,
    })


def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})

    product_id = str(product_id)

    if product_id in cart:
        cart[product_id] += 1
    else:
        cart[product_id] = 1

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('home')


def cart(request):
    cart = request.session.get('cart', {})

    products = Product.objects.filter(id__in=cart.keys())

    cart_items = []
    total = 0

    for product in products:
        quantity = cart.get(str(product.id), 0)
        subtotal = product.price * quantity

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal
        })

        total += subtotal

    return render(request, 'shop/cart.html', {
        'cart_items': cart_items,
        'total': total,
    })


def increase_quantity(request, product_id):
    cart = request.session.get('cart', {})

    product_id = str(product_id)

    if product_id in cart:
        cart[product_id] += 1

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart')


def decrease_quantity(request, product_id):
    cart = request.session.get('cart', {})

    product_id = str(product_id)

    if product_id in cart:
        if cart[product_id] > 1:
            cart[product_id] -= 1
        else:
            del cart[product_id]

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart')


def checkout(request):

    cart = request.session.get('cart', {})

    products = Product.objects.filter(id__in=cart.keys())

    cart_items = []
    total = 0

    for product in products:

        quantity = cart.get(str(product.id), 0)

        subtotal = product.price * quantity

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal
        })

        total += subtotal

    if request.method == 'POST':

        name = request.POST.get('name')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        payment_method = request.POST.get('payment_method')

        order = Order.objects.create(
            name=name,
            phone=phone,
            address=address,
            payment_method=payment_method,
            total_amount=total
        )

        # Save each product in the order
        for product in products:

            quantity = cart.get(str(product.id), 0)

            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=quantity,
                price=product.price
            )

        # Clear cart after successful order
        request.session['cart'] = {}
        request.session.modified = True

        return redirect('order_success')

    return render(request, 'shop/checkout.html', {
        'cart_items': cart_items,
        'total': total,
    })


def order_success(request):
    return render(request, 'shop/order_success.html')


def signup(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():

            messages.error(
                request,
                'Username already exists.'
            )

            return redirect('signup')

        user = User.objects.create_user(
            username=username,
            password=password
        )

        login(request, user)

        return redirect('home')

    return render(request, 'shop/signup.html')


def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('home')

        messages.error(
            request,
            'Invalid username or password.'
        )

    return render(request, 'shop/login.html')


def logout_view(request):

    logout(request)

    return redirect('home')


def orders(request):

    if not request.user.is_authenticated:
        return redirect('login')

    orders = Order.objects.all().order_by('-created_at')

    return render(request, 'shop/orders.html', {
        'orders': orders
    })
def order_detail(request, order_id):

    if not request.user.is_authenticated:
        return redirect('login')

    order = Order.objects.get(id=order_id)

    return render(request, 'shop/order_detail.html', {
        'order': order
    })