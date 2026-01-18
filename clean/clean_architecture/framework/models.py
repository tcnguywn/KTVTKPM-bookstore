from django.db import models


class CustomerModel(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class BookModel(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()

    def __str__(self):
        return self.title


class CartModel(models.Model):
    customer = models.ForeignKey(
        CustomerModel,
        on_delete=models.CASCADE,
        related_name="carts"
    )
    created_at = models.DateTimeField(auto_now_add=True)


class CartItemModel(models.Model):
    cart = models.ForeignKey(
        CartModel,
        on_delete=models.CASCADE,
        related_name="items"
    )
    book = models.ForeignKey(
        BookModel,
        on_delete=models.CASCADE
    )
    quantity = models.IntegerField()
