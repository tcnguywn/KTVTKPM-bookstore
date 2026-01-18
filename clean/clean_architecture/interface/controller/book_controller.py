from infrastructure.repositories.book_repository import BookRepository
from usecases.view_books import ViewBooks

class BookController:

    def list_books(self):
        return ViewBooks(BookRepository()).execute()
