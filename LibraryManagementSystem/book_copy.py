from enum import Enum
from book import Book

class BookStatus(Enum):
    AVAILABLE="AVAILABLE"
    ISSUED="ISSUED"
    LOST="LOST"

class BookCopy:
    def __init__(self,barcode:str,book: Book):
        self.barcode=barcode
        self.book=book
        self._status=BookStatus.AVAILABLE

    def is_available(self):
        return self._status==BookStatus.AVAILABLE

    def set_status(self,status: BookStatus):
        self._status=status


