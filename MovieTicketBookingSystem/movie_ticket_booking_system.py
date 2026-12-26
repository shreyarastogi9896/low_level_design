from threading import Lock
from booking_service import BookingService

class MovieTicketBookingSystem:
    _instance=None
    _instance_lock=Lock()
    def __new__(cls):
        if cls._instance is None:
            with cls._instance_lock:
                if cls._instance is None:
                    cls._instance=super().__new__(cls)
        return cls._instance
    #safety using getattr because init is called every time even when an instance exists 
    def __init__(self):
        if getattr(self,"_initialized",False):
            return 
        self.movies={}
        self.theatres={}
        self.shows={}
        self.booking_service=BookingService()
        self._initialized=True

    def add_movie(self,movie):
        self.movies[movie.movie_id]=movie

    def add_theatre(self,theatre):
        self.theatres[theatre.theatre_id]=theatre

    def add_show(self,show):
        self.shows[show.show_id]=show
        show.screen.add_show(show)
    def get_available_shows(self,movie_id):
        return [show for show in self.shows.values() if show.movie.movie_id==movie_id]
    