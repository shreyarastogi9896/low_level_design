from vehicle import Vehicle
from parking_spot import ParkingSpot
from datetime import datetime
class ParkingTicket:
    def __init__(self,ticket_id,vehicle:Vehicle,parking_spot:ParkingSpot):
        self.__ticket_id=ticket_id
        self.__vehicle=vehicle
        self.__parking_spot=parking_spot
        self.__entry_time=datetime.now()
        self.__exit_time=None
    
    @property
    def get_ticket_id(self):
        return self.__ticket_id
    
    @property
    def get_vehicle(self):
        return self.__vehicle
    
    @property
    def get_parking_spot(self):
        return self.__parking_spot
    
    @property
    def get_entry_time(self):
        return self.__entry_time

    @property
    def get_exit_time(self):
        return self.__exit_time
    
    def close_ticket(self):
        self.__exit_time=datetime.now()
        