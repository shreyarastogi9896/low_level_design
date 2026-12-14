from elevator import Elevator
from controller import Controller
from request import ExternalRequest, InternalRequest
from enums import Direction


elevators=[Elevator(1,initial_floor=0),Elevator(2,initial_floor=5),Elevator(3,initial_floor=10)]

controller=Controller(elevators)


controller.handle_external_request(2,ExternalRequest(7,Direction.UP))


controller.handle_internal_request(2,InternalRequest(9))


controller.step()

for status in controller.get_status():
    print(status)