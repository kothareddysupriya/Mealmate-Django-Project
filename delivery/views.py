from django.shortcuts import render, get_object_or_404
from .models import Customer, Restaurant, Item, Cart

def index(request):
    return render(request, 'delivery/index.html')

def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        email = request.POST.get('email')
        mobile = request.POST.get('mobile')
        address = request.POST.get('address')

        Customer.objects.create(
            username=username,
            password=password,
            email=email,
            mobile=mobile,
            address=address
        )
        return render(request, 'delivery/signin.html')

    return render(request, 'delivery/signup.html')

def signin(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        customer = Customer.objects.filter(username=username, password=password).first()
        if customer:
            restaurants = Restaurant.objects.all()
            if username == 'admin':
                return render(request, 'delivery/admin_home.html', {'restaurants': restaurants})
            else:
                return render(request, 'delivery/customer_home.html', {'restaurants': restaurants, 'username': username})
        else:
            return render(request, 'delivery/fail.html')

    return render(request, 'delivery/signin.html')

def add_restaurant(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        picture = request.POST.get('picture')
        cuisine = request.POST.get('cuisine')
        rating = request.POST.get('rating')

        Restaurant.objects.create(
            name=name,
            picture=picture,
            cuisine=cuisine,
            rating=rating
        )
        restaurants = Restaurant.objects.all()
        return render(request, 'delivery/admin_home.html', {'restaurants': restaurants})

    return render(request, 'delivery/add_restaurant.html')

def show_restaurants(request):
    restaurants = Restaurant.objects.all()
    return render(request, 'delivery/show_restaurants.html', {'restaurants': restaurants})

def update_restaurant(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    if request.method == 'POST':
        restaurant.name = request.POST.get('name')
        restaurant.picture = request.POST.get('picture')
        restaurant.cuisine = request.POST.get('cuisine')
        restaurant.rating = request.POST.get('rating')
        restaurant.save()

        restaurants = Restaurant.objects.all()
        return render(request, 'delivery/admin_home.html', {'restaurants': restaurants})

    return render(request, 'delivery/update_restaurant.html', {'restaurant': restaurant})

def delete_restaurant(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    restaurant.delete()

    restaurants = Restaurant.objects.all()
    return render(request, 'delivery/admin_home.html', {'restaurants': restaurants})

def open_update_menu(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        price = request.POST.get('price')
        is_veg = request.POST.get('is_veg') == 'on'
        picture = request.POST.get('picture')

        Item.objects.create(
            restaurant=restaurant,
            name=name,
            description=description,
            price=price,
            is_veg=is_veg,
            picture=picture
        )

    items = restaurant.items.all()
    return render(request, 'delivery/update_menu.html', {'restaurant': restaurant, 'items': items})

# Customer: View Restaurant Menu
def view_menu(request, restaurant_id, username):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    items = restaurant.items.all()
    return render(request, 'delivery/customer_menu.html', {
        'restaurant': restaurant,
        'items': items,
        'username': username
    })

# Customer: Add Item to Cart
def add_to_cart(request, item_id, username):
    customer = Customer.objects.filter(username=username).first()
    item = get_object_or_404(Item, id=item_id)
    cart, created = Cart.objects.get_or_create(customer=customer)
    cart.items.add(item)

    items = item.restaurant.items.all()
    return render(request, 'delivery/customer_menu.html', {
        'restaurant': item.restaurant,
        'items': items,
        'username': username,
        'message': f"{item.name} added to cart!"
    })

# Customer: View Cart
def show_cart(request, username):
    customer = Customer.objects.filter(username=username).first()
    cart = Cart.objects.filter(customer=customer).first()
    items = cart.items.all() if cart else []
    total_price = cart.total_price() if cart else 0

    return render(request, 'delivery/cart.html', {
        'items': items,
        'total_price': total_price,
        'username': username
    })

# Customer: Checkout & Clear Cart
def checkout(request, username):
    customer = Customer.objects.filter(username=username).first()
    cart = Cart.objects.filter(customer=customer).first()
    total_price = cart.total_price() if cart else 0
    if cart:
        cart.items.clear()

    return render(request, 'delivery/checkout.html', {
        'username': username,
        'total_price': total_price
    })
