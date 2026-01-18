from django.shortcuts import render, redirect
from interface.controller.customer_controller import CustomerController
from interface.controller.book_controller import BookController
from interface.controller.cart_controller import CartController

def register(request):
    if request.method == "POST":
        CustomerController().register(
            request.POST["name"],
            request.POST["email"],
            request.POST["password"]
        )
        return redirect("/login/")
    return render(request, "customer/register.html")


def login_view(request):
    if request.method == "POST":
        customer = CustomerController().login(
            request.POST["email"],
            request.POST["password"]
        )
        if customer:
            request.session["customer_id"] = customer.id
            return redirect("/books/")
    return render(request, "customer/login.html")


def book_list(request):
    books = BookController().list_books()
    return render(request, "book/book_list.html", {"books": books})


def add_to_cart(request, book_id):
    CartController().add(request.session["customer_id"], book_id)
    return redirect("/books/")


def cart_view(request):
    items = CartController().view(request.session["customer_id"])
    return render(request, "cart/cart.html", {"items": items})
