from parking_floor import ParkingFloor
from vehicle import Vehicle
from parking_ticket import ParkingTicket

class ParkingLot:
    def __init__(self,parking_lot_id):
        self.__parking_lot_id=parking_lot_id
        self.__parking_floors=[]
        self.__entry_gates=[]
        self.__exit_gates=[]
        self.__active_tickets={}
        self.__ticket_counter=1
    
    def add_parking_floor(self,floor:ParkingFloor):
        self.__parking_floors.append(floor)

    def add_entry_gate(self,gate):
        self.__entry_gates.append(gate)

    def add_exit_gate(self,gate):
        self.__exit_gates.append(gate)
    
    def park_vehicle(self,vehicle:Vehicle):
        for floor in self.__parking_floors:
            spot=floor.find_available_spot(vehicle)
            if spot is not None:
                spot.park(vehicle)
                ticket=ParkingTicket(self.__ticket_counter,vehicle,spot)
                self.__active_tickets[self.__ticket_counter]=ticket
                self.__ticket_counter+=1
                return ticket
        raise ValueError("No parking spot available.")

    def checkout(self,ticket:ParkingTicket):
        ticket.close_ticket()

        ticket.get_parking_spot.unpark()

        del self.__active_tickets[ticket.get_ticket_id]
    