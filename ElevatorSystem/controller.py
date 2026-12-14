from elevator import Elevator
from request import ExternalRequest, InternalRequest
from enums import ElevatorState

class Controller:
    def __init__(self,elevators: list[Elevator]):
        self.elevators={elevator.elevator_id: elevator for elevator in elevators}

    def get_elevator(self,elevator_id: int):
        return self.elevators.get(elevator_id)
    
    def handle_external_request(self,elevator_id:int, request: ExternalRequest):
        elevator=self.get_elevator(elevator_id)
        if elevator is None:
            raise ValueError("Invalid elevator ID")
        if elevator.state==ElevatorState.OUT_OF_SERVICE:
            raise ValueError("Elevator is out of service")
        elevator.add_request(request.floor)

    def handle_internal_request(self,elevator_id:int,request: InternalRequest):
        elevator=self.get_elevator(elevator_id)
        if elevator is None:
            raise ValueError("Invalid elevator ID")
        if elevator.state==ElevatorState.OUT_OF_SERVICE:
            raise ValueError("Elevator is out of service")
        elevator.add_request(request.destination_floor)

    def step(self):
        for elevator in self.elevators.values():
            if elevator.scheduler.has_requests():
                elevator.move()

    def get_status(self,elevator_id: int=None):
        if elevator_id is not None:
            elevator=self.get_elevator(elevator_id)
            if elevator is None:
                raise ValueError("Invalid elevator ID")
            return self._get_elevator_status(elevator)
        return [self._get_elevator_status(elevator) for elevator in self.elevators.values()]
    
    @staticmethod
    def _get_elevator_status(elevator: Elevator):
        return {
            "elevator_id": elevator.elevator_id,
            "current_floor": elevator.current_floor,
            "direction": elevator.direction.name,
            "state": elevator.state.name,
            "pending_floors": sorted(elevator.scheduler.requests)
        }
            
