class AddToCart:
    def __init__(self, repo):
        self.repo = repo

    def execute(self, customer_id, book_id):
        self.repo.add_item(customer_id, book_id)
