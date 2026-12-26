from threading import Lock
from booking import Booking 
from payment import Payment
from enums import (BookingStatus,SeatStatus)

class BookingService:
    def __init__(self):
        self._lock=Lock()
        self._bookings={}

    def book_seats(self,user,show,seat_ids):
        with self._lock:
            if not seat_ids:
                raise ValueError("Select at least one seat")
            if len(seat_ids)!=len(set(seat_ids)):
                raise ValueError("Duplicate seats selected")
            selected_seats=[]
            for seat_id in seat_ids:
                show_seat=show.show_seats.get(seat_id)
                if show_seat is None:
                    raise ValueError("Invalid seat ID")
                if not show_seat.is_available:
                    raise ValueError("Seat is unavailable")
                selected_seats.append(show_seat)
            for show_seat in selected_seats:
                show_seat.lock(user.user_id)
            booking=Booking(user,show,selected_seats)
            self._bookings[booking.booking_id]=booking
            user.add_booking(booking)
            return booking       

    def confirm_booking(self,booking_id,payment_method,success=True):
        with self._lock:
            booking=self._bookings.get(booking_id)
            if booking is None:
                raise ValueError("Booking not found")
            if booking.status!=BookingStatus.PENDING:
                raise ValueError("Booking is not pending")
            payment=Payment(booking.total_amount, payment_method)
            payment.process_payment(success)
            booking.payment=payment
            if not success:
                for show_seat in booking.show_seats:
                    show_seat.release()
                booking.status=BookingStatus.EXPIRED
                return booking
            for show_seat in booking.show_seats:
                show_seat.expire_lock()
                if (show_seat.status!=SeatStatus.LOCKED or  show_seat.locked_by!=booking.user.user_id):
                    for seat in booking.show_seats:
                        if seat.locked_by==booking.user.user_id:
                            seat.release()
                    booking.status=BookingStatus.EXPIRED
                    payment.refund()
                    raise ValueError("Seat Hold expired. Payment refunded.")
                
            for show_seat in booking.show_seats:
                show_seat.confirm_booking(booking.user.user_id)
            booking.confirm()
            return booking

    def cancel_booking(self,booking_id):
        with self._lock:
            booking=self._bookings.get(booking_id)
            if booking is None:
                raise ValueError("Booking not found")
            if booking.status!=BookingStatus.CONFIRMED:
                raise ValueError("Only confirmed bookings can be cancelled")
            for show_seat in booking.show_seats:
                show_seat.release()
            if booking.payment:
                booking.payment.refund()
            booking.cancel()
            return booking

    def get_booking(self,booking_id):
        return self._bookings.get(booking_id)
        