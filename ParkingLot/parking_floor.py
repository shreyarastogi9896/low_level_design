from parking_spot import ParkingSpot
from vehicle import Vehicle 

class ParkingFloor:
    def __init__(self,floor_no):
        self.__floor_no=floor_no
        self.__parking_spots=[]
    
    @property
    def get_floor_no(self):
        return self.__floor_no
    
    def add_parking_spot(self,spot:ParkingSpot):
        self.__parking_spots.append(spot)

    def find_available_spot(self,vehicle:Vehicle):
        for spot in self.__parking_spots:
            if spot.can_park(vehicle):
                return spot
        return None



