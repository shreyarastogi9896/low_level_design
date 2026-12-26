class User:
    def __init__(self,user_id,name,email):
        self.user_id=user_id
        self.name=name
        self.email=email
        self.bookings=[]

    def add_booking(self,booking):
        self.bookings.append(booking)

    
        