from django.shortcuts import render, redirect

# Create your views here.
from django.shortcuts import render
from .models import Book

def book_list(request):
    if not request.session.get("customer_id"):
        return redirect("login")

    books = Book.objects.all()
    return render(request, "book/book_list.html", {"books": books})