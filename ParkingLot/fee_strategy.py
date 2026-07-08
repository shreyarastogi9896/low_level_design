from abc import ABC,abstractmethod
from parking_ticket import ParkingTicket
from datetime import datetime
import math
class FeeStrategy(ABC):
    @abstractmethod
    def calculate_fee(self,ticket:ParkingTicket):
        pass
    
class HourlyFeeStrategy(FeeStrategy):
    
    Rate_Per_Hour=20
    def calculate_fee(self, ticket):
        duration=datetime.now()-ticket.get_entry_time
        hours=max(1,math.ceil(duration.total_seconds()/3600))
        print(hours)
        return hours*self.Rate_Per_Hour