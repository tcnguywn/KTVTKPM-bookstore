
from framework.models import (
    CartModel,
    CartItemModel,
    CustomerModel,
    BookModel
)

class CartRepository:

    def get_or_create_cart(self, customer_id):
        customer = CustomerModel.objects.get(id=customer_id)
        cart, _ = CartModel.objects.get_or_create(customer=customer)
        return cart

    def add_item(self, customer_id, book_id):
        cart = self.get_or_create_cart(customer_id)
        book = BookModel.objects.get(id=book_id)

        item, created = CartItemModel.objects.get_or_create(
            cart=cart,
            book=book,
            defaults={"quantity": 1}
        )

        if not created:
            item.quantity += 1
            item.save()

    def get_items(self, customer_id):
        cart = CartModel.objects.filter(customer_id=customer_id).first()
        if not cart:
            return []
        return cart.items.all()

