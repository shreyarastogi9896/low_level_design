import uuid
from datetime import datetime
from enums import BookingStatus

class Booking:
    def __init__(self,user,show,show_seats):
        self.booking_id=str(uuid.uuid4())
        self.user=user
        self.show=show
        self.show_seats=show_seats
        self.total_amount=sum(seat.price for seat in show_seats)
        self.status=BookingStatus.PENDING
        self.created_at=datetime.now()
        self.payment=None

    def confirm(self):
        self.status=BookingStatus.CONFIRMED

    def cancel(self):
        self.status=BookingStatus.CANCELLED
        