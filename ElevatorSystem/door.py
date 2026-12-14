from enums import DoorState
class Door:
    def __init__(self):
        self.state=DoorState.CLOSED
    def open(self):
        if self.state==DoorState.OPEN:
            return
        self.state=DoorState.OPEN
        print("Door Opened")
    def close(self):
        if self.state==DoorState.CLOSED:
            return 
        self.state=DoorState.CLOSED
        print("Door closed")
        
