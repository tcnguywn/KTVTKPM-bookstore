from infrastructure.repositories.cart_repository import CartRepository
from usecases.add_to_cart import AddToCart
from usecases.view_cart import ViewCart

class CartController:

    def add(self, customer_id, book_id):
        AddToCart(CartRepository()).execute(customer_id, book_id)

    def view(self, customer_id):
        return ViewCart(CartRepository()).execute(customer_id)
