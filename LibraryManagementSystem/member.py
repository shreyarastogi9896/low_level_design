class Member:

    MAX_BOOKS=3
    def __init__(self,member_id: str, name: str,contact_info: str):
        self.member_id=member_id
        self.name=name
        self.contact_info=contact_info
        self.loans=[]

    def borrow_book(self,loan):
        self.loans.append(loan)

    def return_book(self,loan):
        if loan in self.loans:
            loan.mark_returned()

    def get_active_loans(self):
        return [loan for loan in self.loans if loan.status.value=="ACTIVE"]

    def get_loan_history(self):
        return self.loans.copy()
    
        

    