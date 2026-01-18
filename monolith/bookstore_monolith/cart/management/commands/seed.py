from django.core.management.base import BaseCommand
from customer.models import Customer
from book.models import Book
from cart.models import Cart, CartItem


class Command(BaseCommand):
    help = "Seed initial data for monolith bookstore"

    def handle(self, *args, **kwargs):
        self.stdout.write("Seeding data...")

        # ======================
        # CUSTOMER
        # ======================
        customer1 = Customer.objects.create(
            name="Nguyen Van A",
            email="a@gmail.com",
            password="123456"
        )

        customer2 = Customer.objects.create(
            name="Tran Thi B",
            email="b@gmail.com",
            password="123456"
        )

        customer3 = Customer.objects.create(
            name="Le Van C",
            email="c@gmail.com",
            password="123456"
        )

        # ======================
        # BOOK
        # ======================
        book1 = Book.objects.create(
            title="Clean Code",
            author="Robert C. Martin",
            price=120.00,
            stock=10
        )

        book2 = Book.objects.create(
            title="Design Patterns",
            author="Gang of Four",
            price=150.00,
            stock=5
        )

        book3 = Book.objects.create(
            title="Microservices",
            author="Sam Newman",
            price=180.00,
            stock=8
        )

        # ======================
        # CART
        # ======================
        cart1 = Cart.objects.create(customer=customer1)
        cart2 = Cart.objects.create(customer=customer2)

        # ======================
        # CART ITEMS
        # ======================
        CartItem.objects.create(
            cart=cart1,
            book=book1,
            quantity=2
        )

        CartItem.objects.create(
            cart=cart1,
            book=book2,
            quantity=1
        )

        CartItem.objects.create(
            cart=cart2,
            book=book3,
            quantity=3
        )

        self.stdout.write(self.style.SUCCESS("Seed data inserted successfully!"))
