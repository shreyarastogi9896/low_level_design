class Screen:
    def __init__(self,screen_id, name):
        self.screen_id=screen_id
        self.name=name
        self.seats=[]
        self.shows=[]

    def add_seat(self,seat):
        self.seats.append(seat)

    def add_show(self,show):
        self.shows.append(show)

        