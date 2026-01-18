from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login

from customer.models import Customer


def register(request):
    if request.method == "POST":
        Customer.objects.create(
            name=request.POST["name"],
            email=request.POST["email"],
            password=request.POST["password"]
        )
        return redirect("login")
    return render(request, "customer/register.html")


def login_view(request):
    if request.method == "POST":
        customer = Customer.objects.filter(
            email=request.POST["email"],
            password=request.POST["password"]
        ).first()

        if customer:
            request.session["customer_id"] = customer.id
            return redirect("book_list")

    return render(request, "customer/login.html")