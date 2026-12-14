from enum import Enum

class Direction(Enum):
    UP=1
    DOWN=2
    NONE=3


class ElevatorState(Enum):
    IDLE=1
    MOVING=2
    DOOR_OPEN=3
    OUT_OF_SERVICE=4

class DoorState(Enum):
    OPEN=1
    CLOSED=2
    

