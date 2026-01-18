import requests
from django.shortcuts import render, redirect

CUSTOMER_SERVICE = "http://localhost:8001"
BOOK_SERVICE = "http://localhost:8002"
CART_SERVICE = "http://localhost:8003"

def login_page(request):
    if request.method == "POST":
        res = requests.post(
            f"{CUSTOMER_SERVICE}/customers/login/",
            json={
                "email": request.POST["email"],
                "password": request.POST["password"],
            }
        )
        if res.status_code == 200:
            request.session["customer"] = res.json()
            return redirect("books")
        return render(request, "login.html", {"error": "Invalid credentials"})
    return render(request, "login.html")

def register_page(request):
    if request.method == "POST":
        requests.post(
            f"{CUSTOMER_SERVICE}/customers/register/",
            json={
                "name": request.POST["name"],
                "email": request.POST["email"],
                "password": request.POST["password"],
            }
        )
        return redirect("login")
    return render(request, "register.html")

def book_page(request):
    books = requests.get(f"{BOOK_SERVICE}/books/").json()
    return render(request, "book_list.html", {"books": books})

def add_to_cart(request):
    customer = request.session.get("customer")

    requests.post(
        f"{CART_SERVICE}/cart/add/",
        json={
            "customer_id": customer["id"],
            "book_id": request.POST["book_id"],
            "quantity": 1,
        },
    )

    return redirect(request.META.get("HTTP_REFERER", "/books/"))


def cart_page(request):
    customer = request.session.get("customer")
    cart = requests.get(
        f"{CART_SERVICE}/cart/{customer['id']}/"
    ).json()

    return render(request, "cart.html", {"items": cart.get("items", [])})
