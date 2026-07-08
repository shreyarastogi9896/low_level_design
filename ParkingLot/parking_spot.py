from vehicle import Vehicle
from vehicle_type import VehicleType
class ParkingSpot:
    def __init__(self,spot_id,spot_type: VehicleType):
        self.__spot_id=spot_id
        self.__spot_type=spot_type
        self.__is_occupied=False
        self.__vehicle=None

    @property
    def get_spot_id(self):
        return self.__spot_id
    
    @property
    def get__spot_type(self):
        return self.__spot_type
    
    @property
    def get_vehicle(self):
        return self.__vehicle
    
    @property
    def is_available(self):
        return not self.__is_occupied

    def can_park(self,vehicle:Vehicle):
        if self.is_available and self.get__spot_type==vehicle.get_vehicle_type:
            return True
        return False
    
    def park(self,vehicle:Vehicle) -> None:
        if self.__is_occupied:
            raise ValueError("This spot is already occupied")
        if vehicle.get_vehicle_type!=self.get__spot_type:
            raise ValueError("Vehicle type is not same as spot type")
        self.__vehicle=vehicle
        self.__is_occupied=True

    def unpark(self) -> None:
        if not self.__is_occupied:
            return ValueError("Spot is already empty")
        self.__is_occupied=False
        self.__vehicle=None
    
        