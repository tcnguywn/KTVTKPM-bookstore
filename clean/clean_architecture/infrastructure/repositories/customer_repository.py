from framework.models import CustomerModel

class CustomerRepository:

    def create(self, name, email, password):
        return CustomerModel.objects.create(
            name=name,
            email=email,
            password=password
        )

    def authenticate(self, email, password):
        return CustomerModel.objects.filter(
            email=email,
            password=password
        ).first()
