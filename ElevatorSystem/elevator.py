from enums import Direction,ElevatorState
from door import Door
from scheduler import ElevatorScheduler
import inspect
print(inspect.signature(ElevatorScheduler.add_request))
class Elevator:
    def __init__(self,elevator_id:int,initial_floor:int=0):
        self.elevator_id=elevator_id
        self.current_floor=initial_floor
        self.state=ElevatorState.IDLE
        self.direction=Direction.NONE
        self.door=Door()
        self.scheduler=ElevatorScheduler()

    def add_request(self,floor: int):
        self.scheduler.add_request(floor)
        if self.state==ElevatorState.IDLE:
            self.state=ElevatorState.MOVING

    def move(self):
        if not self.scheduler.has_requests():
            self.state=ElevatorState.IDLE
            self.direction=Direction.NONE
            return 
        next_floor=self.scheduler.get_next_floor(self.current_floor,self.direction)
        if next_floor==self.current_floor:
            self.stop()
            return 
        if next_floor>self.current_floor:
            self.direction=Direction.UP
        else:
            self.direction=Direction.DOWN
        self.state=ElevatorState.MOVING
        if self.direction==Direction.UP:
            self.current_floor+=1
        else:
            self.current_floor-=1
        if self.current_floor==next_floor:
            self.stop()

    def stop(self):
        self.state=ElevatorState.DOOR_OPEN
        self.door.open()
        self.scheduler.remove_request(self.current_floor)
        self.door.close()
        if self.scheduler.has_requests():
            self.state=ElevatorState.MOVING
        else:
            self.state=ElevatorState.IDLE
            self.direction=Direction.NONE
        