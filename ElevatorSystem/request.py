from abc import ABC
from enums import Direction

class Request(ABC):
    pass

class ExternalRequest(Request):
    def __init__(self,floor:int, direction: Direction):
        self.floor=floor
        self.direction=direction

class InternalRequest(Request):
    def __init__(self,destination_floor: int):
        self.destination_floor=destination_floor
        