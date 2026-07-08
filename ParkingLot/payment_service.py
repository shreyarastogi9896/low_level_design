from fee_strategy import FeeStrategy
from parking_ticket import ParkingTicket
class PaymentService:
    def __init__(self,strategy:FeeStrategy):
        self.__fee_strategy=strategy

    def calculate_fee(self,ticket:ParkingTicket):
        return self.__fee_strategy.calculate_fee(ticket)
    
    def process_payment(self, amount):
        print(f"Payment of ₹{amount} successful")
        return True