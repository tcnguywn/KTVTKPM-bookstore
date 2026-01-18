from django.core.management.base import BaseCommand
from framework.models import (
    CustomerModel,
    BookModel,
    CartModel,
    CartItemModel
)


class Command(BaseCommand):
    help = "Seed initial data for clean architecture demo"

    def handle(self, *args, **kwargs):

        # ======================
        # CUSTOMERS (3 records)
        # ======================
        customers = [
            {
                "name": "Nguyen Van A",
                "email": "a@gmail.com",
                "password": "123"
            },
            {
                "name": "Tran Thi B",
                "email": "b@gmail.com",
                "password": "123"
            },
            {
                "name": "Le Van C",
                "email": "c@gmail.com",
                "password": "123"
            }
        ]

        customer_objs = []
        for c in customers:
            obj, _ = CustomerModel.objects.get_or_create(
                email=c["email"],
                defaults={
                    "name": c["name"],
                    "password": c["password"]
                }
            )
            customer_objs.append(obj)

        # ======================
        # BOOKS (4 records)
        # ======================
        books = [
            {
                "title": "Clean Architecture",
                "author": "Robert C. Martin",
                "price": 120,
                "stock": 10
            },
            {
                "title": "Clean Code",
                "author": "Robert C. Martin",
                "price": 100,
                "stock": 15
            },
            {
                "title": "Microservices Patterns",
                "author": "Chris Richardson",
                "price": 150,
                "stock": 8
            },
            {
                "title": "Building Microservices",
                "author": "Sam Newman",
                "price": 170,
                "stock": 5
            }
        ]

        book_objs = []
        for b in books:
            obj, _ = BookModel.objects.get_or_create(
                title=b["title"],
                defaults={
                    "author": b["author"],
                    "price": b["price"],
                    "stock": b["stock"]
                }
            )
            book_objs.append(obj)

        # ======================
        # CARTS (3 records)
        # ======================
        cart_objs = []
        for customer in customer_objs:
            cart, _ = CartModel.objects.get_or_create(
                customer=customer
            )
            cart_objs.append(cart)

        # ======================
        # CART ITEMS (4 records)
        # ======================
        cart_items = [
            {
                "cart": cart_objs[0],
                "book": book_objs[0],
                "quantity": 1
            },
            {
                "cart": cart_objs[0],
                "book": book_objs[1],
                "quantity": 2
            },
            {
                "cart": cart_objs[1],
                "book": book_objs[2],
                "quantity": 1
            },
            {
                "cart": cart_objs[2],
                "book": book_objs[3],
                "quantity": 3
            }
        ]

        for item in cart_items:
            CartItemModel.objects.get_or_create(
                cart=item["cart"],
                book=item["book"],
                defaults={
                    "quantity": item["quantity"]
                }
            )

        self.stdout.write(
            self.style.SUCCESS("Seed data inserted successfully (idempotent)")
        )
