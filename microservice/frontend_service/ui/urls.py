from django.urls import path
from .views import (
    login_page, register_page,
    book_page, cart_page, add_to_cart
)

urlpatterns = [
    path("login/", login_page, name="login"),
    path("register/", register_page, name="register"),
    path("books/", book_page, name="books"),
    path("cart/", cart_page, name="cart"),
    path("cart/add/", add_to_cart, name="add_to_cart"),
]
