from enums import Direction
class ElevatorScheduler:
    def __init__(self):
        self.requests=set()

    def add_request(self,floor: int):
        self.requests.add(floor)

    def remove_request(self,floor: int):
        self.requests.discard(floor)

    def has_requests(self):
        return bool(self.requests)

    #LOOK style algorithm to determine the next floor based on current direction and requests

    def get_next_floor(self,current_floor: int, direction: Direction):
        if not self.requests:
            return None
        if current_floor in self.requests:
            return current_floor
        if direction==Direction.UP:
            higher_floors=[floor for floor in self.requests if floor>current_floor]
            if higher_floors:
                return min(higher_floors)
            lower_floors=[floor for floor in self.requests if floor<current_floor]
            if lower_floors:
                return max(lower_floors)
            return None
        elif direction==Direction.DOWN:
            lower_floors=[floor for floor in self.requests if floor<current_floor]
            if lower_floors:
                return max(lower_floors)
            higher_floors=[floor for floor in self.requests if floor>current_floor]
            if higher_floors:
                return min(higher_floors)
            return None
        else:
            if self.requests:
                closest_floor=min(self.requests,key=lambda x: abs(x-current_floor))
                return closest_floor
            return None