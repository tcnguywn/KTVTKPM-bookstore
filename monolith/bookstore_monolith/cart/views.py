from django.shortcuts import redirect, render, get_object_or_404
from pyarrow import nulls

from .models import Cart, CartItem
from book.models import Book
from customer.models import Customer

def add_to_cart(request, book_id):
    customer_id = request.session.get("customer_id")
    if not customer_id:
        return redirect("login")

    customer = Customer.objects.get(id=customer_id)
    book = get_object_or_404(Book, id=book_id)

    cart, _ = Cart.objects.get_or_create(customer=customer)
    item, created = CartItem.objects.get_or_create(
        cart=cart,
        book=book
    )

    if not created:
        item.quantity += 1
        item.save()

    return redirect(request.META.get("HTTP_REFERER", "/books/"))
def cart_view(request):
    customer_id = request.session.get("customer_id")
    if not customer_id:
        return redirect("login")

    customer = Customer.objects.get(id=customer_id)
    cart = Cart.objects.filter(customer=customer).first()
    items = CartItem.objects.filter(cart=cart) if cart else []

    return render(request, "cart/cart.html", {"items": items})
