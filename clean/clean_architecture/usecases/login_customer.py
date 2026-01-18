class LoginCustomer:
    def __init__(self, repo):
        self.repo = repo

    def execute(self, email, password):
        return self.repo.authenticate(email, password)
