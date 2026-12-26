from datetime import datetime
from enums import SeatType
from movie import Movie
from seat import Seat
from screen import Screen
from theatre import Theatre
from show import Show
from user import User
from movie_ticket_booking_system import MovieTicketBookingSystem

def main():

    system=MovieTicketBookingSystem()

    
    movie=Movie("M1","ABC","A science fiction",148)
    system.add_movie(movie)

    
    theatre=Theatre("T1","PVR","Meerut")
    screen=Screen("S1","Screen 1")

    screen.add_seat(Seat("A1","A",1,SeatType.NORMAL))
    screen.add_seat(Seat("A2","A",2,SeatType.NORMAL))
    screen.add_seat(Seat("B1","B",1,SeatType.PREMIUM))

    theatre.add_screen(screen)
    system.add_theatre(theatre)

    
    show=Show("SH1",movie,screen,datetime(2026,12,27, 18, 0),datetime(2026,12,27,20,30),200,350)

    system.add_show(show)
    user = User("U1","Alice","alice@example.com")
    print("Available seats:")
    for show_seat in show.get_available_seats():
        print(show_seat.seat.seat_id,show_seat.price)

    
    booking=system.booking_service.book_seats(user,show,["A1","B1"])

    print("\nBooking ID:",booking.booking_id)
    print("Amount:",booking.total_amount)
    print("Status:",booking.status.value)

    
    system.booking_service.confirm_booking(booking.booking_id,"UPI",success=True)

    print("\nAfter payment:")
    print("Booking:",booking.status.value)
    print("Payment:",booking.payment.status.value)

    print("\nRemaining seats:")
    for show_seat in show.get_available_seats():
        print(show_seat.seat.seat_id)

if __name__ == "__main__":
    main()