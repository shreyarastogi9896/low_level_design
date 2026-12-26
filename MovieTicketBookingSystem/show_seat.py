from datetime import datetime,timedelta
from enums import SeatStatus

class ShowSeat: 
    HOLD_DURATION_MINUTES=5
    def __init__(self,seat,price):
        self.seat=seat
        self.price=price
        self.status=SeatStatus.AVAILABLE
        self.locked_by=None
        self.locked_until=None

    def expire_lock(self):
        if (self.status==SeatStatus.LOCKED and self.locked_until and self.locked_until<=datetime.now()):
            self.release()

    def is_available(self):
        self.expire_lock()
        return self.status==SeatStatus.AVAILABLE

    def lock(self,user_id):
        if not self.is_available():
            raise ValueError(f"Seat {self.seat.seat_id} is unavailable")

        self.status=SeatStatus.LOCKED
        self.locked_by=user_id
        self.locked_until=datetime.now()+timedelta(minutes=self.HOLD_DURATION_MINUTES)

    def confirm_booking(self,user_id):
        self.expire_lock()
        if (self.status!=SeatStatus.LOCKED or self.locked_by!=user_id):
            raise ValueError("Seat lock is invalid or expired")
        self.status=SeatStatus.BOOKED
        self.locked_by=None
        self.locked_until=None
        self.status=SeatStatus.BOOKED

    def release(self):
        self.status=SeatStatus.AVAILABLE
        self.locked_by=None
        self.locked_until=None
        