from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Customer
import hashlib


@api_view(['POST'])
def register(request):
    data = request.data
    customer = Customer.objects.create(
        name=data['name'],
        email=data['email'],
        password=data['password']
    )
    return Response({"message": "Registered successfully"})

@api_view(['POST'])
def login(request):
    data = request.data
    try:
        customer = Customer.objects.get(
            email=data['email'],
            password=data['password']
        )
        return Response({
            "id": customer.id,
            "name": customer.name,
            "email": customer.email
        })
    except Customer.DoesNotExist:
        return Response({"error": "Invalid credentials"}, status=401)
