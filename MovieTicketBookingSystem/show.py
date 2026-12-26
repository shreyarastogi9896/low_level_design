from enums import SeatType
from show_seat import ShowSeat

class Show:
    def __init__(self,show_id, movie,screen,start_time,end_time,normal_price,premium_price):
        self.show_id=show_id
        self.movie=movie
        self.screen=screen
        self.start_time=start_time
        self.end_time=end_time
        self.show_seats={}

        for seat in screen.seats:
            if seat.seat_type==SeatType.NORMAL:
                price=normal_price
            else:
                price=premium_price

            self.show_seats[seat.seat_id]=ShowSeat(seat,price)

    def get_available_seats(self):
        return [show_seat for show_seat in self.show_seats.values() if show_seat.is_available()]
    

        
        