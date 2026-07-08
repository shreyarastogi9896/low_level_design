from parking_lot import ParkingLot
from vehicle import Vehicle
from parking_ticket import ParkingTicket
class EntryGate:
    def __init__(self, gate_id,parking_lot:ParkingLot):
        self.__gate_id=gate_id
        self.__parking_lot=parking_lot
    
    def get_gate_id(self):
        return self.__gate_id
    
    def park_vehicle(self,vehicle:Vehicle)->ParkingTicket:
        return self.__parking_lot.park_vehicle(vehicle)

