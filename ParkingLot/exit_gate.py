from parking_lot import ParkingLot
from payment_service import PaymentService
class ExitGate:
    def __init__(self,gate_id,parking_lot:ParkingLot,payment_service:PaymentService):
        self.__gate_id=gate_id
        self.__parking_lot=parking_lot
        self.__payment_service=payment_service

    def checkout(self,ticket):
        amount=self.__payment_service.calculate_fee(ticket)
        success=self.__payment_service.process_payment(amount)
        if success:
            self.__parking_lot.checkout(ticket)
            return amount
        
        else:
            raise Exception("Payment Failed")
    