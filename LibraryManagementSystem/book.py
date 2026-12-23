class Book:
    def __init__(self, isbn: str, title: str,author: str, publication_year: int):
        self.isbn=isbn
        self.title=title
        self.author=author
        self.publication_year=publication_year
        self.copies=[]

    def add_copy(self,book_copy):
        self.copies.append(book_copy)

    def get_available_copies(self):
        return [copy for copy in self.copies if copy.is_available()]

    
