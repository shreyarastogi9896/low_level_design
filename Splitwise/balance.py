import threading
from typing import Dict,List,Optional,TYPE_CHECKING
if TYPE_CHECKING:
    from user import User

#from user import User
class Balance:
    def __init__(self,owner: 'User'):
        self._owner=owner
        self._balances: Dict['User',float]={}
        self._lock=threading.Lock()
    def get_balance(self)-> Dict['User',float]:
        return self._balances
    def adjust_balance(self, other: 'User', amount: float):
        with self._lock:
            if self._owner==other:
                return 
            if other in self._balances:
                self._balances[other]+=amount
            else:
                self._balances[other]=amount

    def show_balance(self):
        print(f"Balance sheet for {self._owner.get_name()}")
        if not self._balances:
            print("No balance pending")
            return 
        amt_to_pay=0
        amt_to_receive=0
        for other,amount in self._balances.items():
            if amount>0:
                print(f"{other.get_name()} owes {self._owner.get_name()} Rs.{amount: .2f}")
                amt_to_receive+=amount
            elif amount<0:
                print(f"{self._owner.get_name()} owes {other.get_name()} Rs.{amount: .2f} ")
                amt_to_pay-=amount
        print(f"Total owed to {self._owner.get_name()} = {amt_to_receive: .2f}")
        print(f"Total owes to {self._owner.get_name()} = {abs(amt_to_pay): .2f}")

