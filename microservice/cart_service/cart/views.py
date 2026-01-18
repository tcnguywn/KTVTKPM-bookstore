from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Cart, CartItem

@api_view(['POST'])
def add_to_cart(request):
    data = request.data
    cart, _ = Cart.objects.get_or_create(customer_id=data['customer_id'])

    item, created = CartItem.objects.get_or_create(
        cart=cart,
        book_id=data['book_id'],
        defaults={'quantity': data['quantity']}
    )

    if not created:
        item.quantity += data['quantity']
        item.save()

    return Response({"message": "Book added to cart"})

@api_view(['GET'])
def view_cart(request, customer_id):
    cart = Cart.objects.get(customer_id=customer_id)
    items = CartItem.objects.filter(cart=cart)

    result = []
    for item in items:
        result.append({
            "book_id": item.book_id,
            "quantity": item.quantity
        })

    return Response({
        "customer_id": customer_id,
        "items": result
    })
