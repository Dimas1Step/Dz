from django.shortcuts import render,redirect
from .models import getShop, getShopById

def index(request):
    return render(request, "main/index.html", context={"products": getShop()})

def product_page(request, id):
    product = getShopById(id)[0]
    return render(request, "main/product.html", context={"product": product})
def add_to_cart(request, id):
    cart = request.session.get('cart', {})
    product = getShopById(id)[0]
    pid = str(product.id)
    
    if pid in cart:
        cart[pid]['quantity'] += 1
    else:
        cart[pid] = {
            'name': product.name,
            'price': float(product.price),
            'quantity': 1
        }
    
    request.session['cart'] = cart
    return redirect('cart')

def cart_view(request):
    cart = request.session.get('cart', {})
    total = 0
    for item in cart.values():
        item['total'] = item['price'] * item['quantity']
        total += item['total']
    return render(request, 'main/cart.html', {'cart': cart, 'total': total})
