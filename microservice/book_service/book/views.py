from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Book

@api_view(['GET'])
def book_list(request):
    books = Book.objects.all()
    data = [
        {
            "id": b.id,
            "title": b.title,
            "author": b.author,
            "price": b.price,
            "stock": b.stock
        }
        for b in books
    ]
    return Response(data)
