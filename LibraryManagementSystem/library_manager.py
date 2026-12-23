import threading
from typing import Dict, List
from book import Book
from book_copy import BookCopy,BookStatus
from member import Member
from book_loan import BookLoan
#singleton only one library manager instance

class LibraryManager:
    _instance=None
    _instance_lock=threading.Lock()

    def __new__(cls):
        if cls._instance is None:
            with cls._instance_lock:
                if cls._instance is None:
                    cls._instance=super().__new__(cls)
                    cls._instance._initialized=False
                    return cls._instance

    def __init__(self):
        with self._instance_lock:
            if not self._initialized:
                self._books: Dict[str,Book]={}
                self._members: Dict[str,Member]={}
                self._copies: Dict[str,BookCopy]={}
                self._lock=threading.RLock()
                self._initialized=True

    @classmethod
    def get_instance(cls):
        return cls()

    def add_book(self,book: Book):
        with self._lock:
            if book.isbn in self._books:
                raise ValueError("Book already exists")
            self._books[book.isbn]=book

    def add_book_copy(self,isbn: str,book_copy: BookCopy):
        with self._lock:
            book=self._books.get(isbn)
            if book is None:
                raise ValueError("Book not found")
            if book_copy.barcode in self._copies:
                raise ValueError("Copy already exists")
            if book_copy.book is not book:
                raise ValueError("This copy belongs to another book")
            book.add_copy(book_copy)
            self._copies[book_copy.barcode]=book_copy

    def register_member(self,member: Member):
        with self._lock:
            if member.member_id in self._members:
                raise ValueError("Member already exists")
            self._members[member.member_id]=member

    def borrow_book(self,member_id:str,isbn:str)-> BookLoan:
            with self._lock:
                member=self._members.get(member_id)
                book=self._books.get(isbn)
                if member is None:
                    raise ValueError("Member not found")
                if book is None:
                    raise ValueError("Book not found")
                if len(member.get_active_loans())>=Member.MAX_BOOKS:
                    raise ValueError("Borrowing limit reached")
                available_copies=book.get_available_copies()
                if not available_copies:
                    raise ValueError("No copies available")
                book_copy=available_copies[0]
                loan=BookLoan(member,book_copy)
                member.borrow_book(loan)
                book_copy.set_status(BookStatus.ISSUED)
                return loan

    def return_book(self,member_id: str, barcode: str)-> BookLoan:
        with self._lock:
            member=self._members.get(member_id)
            if member is None:
                raise ValueError("Member not found")
            book_copy=self._copies.get(barcode)
            if book_copy is None:
                raise ValueError("Book Copy not found")
            active_loan=None
            for loan in member.get_active_loans():
                if loan.book_copy.barcode==barcode:
                    active_loan=loan
                    break
                if active_loan is None:
                    raise ValueError("No active loan found")
                member.return_book(active_loan)
                book_copy.set_status(BookStatus.AVAILABLE)
                return active_loan

    def search_books(self,keyword:str)->List[Book]:
        with self._lock:
            keyword=keyword.lower()
            return [book for book in self._books.values() if keyword in book.title.lower() or keyword in book.author.lower() or keyword in book.isbn.lower()]
        

