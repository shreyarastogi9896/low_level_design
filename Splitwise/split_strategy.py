from abc import ABC,abstractmethod
from typing import List,Optional
from split import Split
from user import User

class SplitStrategy(ABC):
    @abstractmethod
    def calculate_splits(self,total_amount: float,paid_by: 'User', participants: List['User'],split_values: Optional[List[float]])->List['Split']:
        pass
class EqualSplitStrategy(SplitStrategy):
    def calculate_splits(self,total_amount: float,paid_by: 'User', participants: List['User'],split_values: Optional[List[float]])->List['Split']:
        splits=[]
        req=total_amount/len(participants)
        for participant in participants:
            splits.append(Split(participant,req))
        return splits
#more strategies can be added