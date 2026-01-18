from infrastructure.repositories.customer_repository import CustomerRepository
from usecases.register_customer import RegisterCustomer
from usecases.login_customer import LoginCustomer

class CustomerController:

    def register(self, name, email, password):
        return RegisterCustomer(CustomerRepository()).execute(
            name, email, password
        )

    def login(self, email, password):
        return LoginCustomer(CustomerRepository()).execute(
            email, password
        )
