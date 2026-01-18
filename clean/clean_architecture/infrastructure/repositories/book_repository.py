from framework.models import BookModel

class BookRepository:

    def get_all(self):
        return BookModel.objects.all()

    def get_by_id(self, book_id):
        return BookModel.objects.get(id=book_id)
