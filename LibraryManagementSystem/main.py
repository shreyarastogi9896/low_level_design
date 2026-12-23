from book import Book
from book_copy import BookCopy
from member import Member
from library_manager import LibraryManager

def main():
    library=LibraryManager.get_instance()
    book=Book("101","programming with python", "robert martin",2010)
    library.add_book(book)

    copy1=BookCopy("BC01",book)
    copy2=BookCopy("BC02",book)
    library.add_book_copy("101",copy1)
    library.add_book_copy("101",copy2)

    alice=Member("M1","alice","alice123@gmail.com")
    bob=Member("M2","bob","bob123@gmail.com")
    library.register_member(alice)
    library.register_member(bob)

    loan=library.borrow_book("M1","101")
    print("Alice borrowed:",loan.book_copy.barcode)
    print("Copy 1 available: ", copy1.is_available())
    print("Copy 2 available: ",copy2.is_available())

    loan2=library.borrow_book("M2","101")
    print("Bob borrowed:", loan2.book_copy.barcode)
    print("Copy 1 available: ", copy1.is_available())
    print("Copy 2 available: ",copy2.is_available())

if __name__=="__main__": 
    main()
    