from vehicle_type import VehicleType
class Vehicle:
    def __init__(self,number_plate,vehicle_type:VehicleType):
        self.__number_plate=number_plate
        self.__vehicle_type=vehicle_type
    
    @property
    def get_number_plate(self):
        return self.__number_plate

    @property
    def get_vehicle_type(self):
        return self.__vehicle_type