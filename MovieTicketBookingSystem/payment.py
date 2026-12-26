import uuid
from datetime import datetime
from enums import PaymentStatus

class Payment:
    def __init__(self,amount,method):
        self.payment_id=str(uuid.uuid4())
        self.amount=amount
        self.method=method
        self.status=PaymentStatus.PENDING
        self.payment_time=None

    def process_payment(self,success=True):
        if success:
            self.status=PaymentStatus.SUCCESS
            self.payment_time=datetime.now()
        else:
            self.status=PaymentStatus.FAILED

    def refund(self):
        if self.status==PaymentStatus.SUCCESS:
            self.status=PaymentStatus.REFUNDED
        

        