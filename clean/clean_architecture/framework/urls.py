from django.urls import path

from usecases import add_to_cart, view_cart
from .views import *

urlpatterns = [
    path("register/", register),
    path("login/", login_view),
    path("books/", book_list),
    path("cart/add/<int:book_id>/", add_to_cart),
    path("cart/", cart_view),
]
