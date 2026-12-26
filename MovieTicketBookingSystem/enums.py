from enum import Enum

class SeatType(Enum):
    NORMAL="NORMAL"
    PREMIUM="PREMIUM"

class SeatStatus(Enum):
    AVAILABLE="AVAILABLE"
    LOCKED="LOCKED"
    BOOKED="BOOKED"

class BookingStatus(Enum):
    PENDING="PENDING"
    CONFIRMED="CONFIRMED"
    CANCELLED="CANCELLED"
    EXPIRED="EXPIRED"

class PaymentStatus(Enum):
    PENDING="PENDING"
    SUCCESS="SUCCESS"
    FAILED="FAILED"
    REFUNDED="REFUNDED"

    