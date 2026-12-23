from datetime import datetime,timedelta
from enum import Enum
import uuid

class LoanStatus(Enum):
    ACTIVE="ACTIVE"
    RETURNED="RETURNED"

class BookLoan:
    LOAN_DURATION_DAYS=14
    def __init__(self,member,book_copy):
        self.loan_id=str(uuid.uuid4())
        self.book_copy=book_copy
        self.issue_date=datetime.now()
        self.due_date=self.issue_date+timedelta(days=14)
        self.return_date=None
        self.status=LoanStatus.ACTIVE

    def mark_returned(self):
        self.return_date=datetime.now()
        self.status=LoanStatus.RETURNED

    def is_overdue(self):
        end_date=self.return_date or datetime.now()
        return end_date>self.due_date

    
    