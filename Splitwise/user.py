import uuid
from balance import Balance
class User:
    def __init__(self,name: str,email: str):
        self._id=str(uuid.uuid4())
        self._name=name
        self._email=email
        self._balance=Balance(self)

    #getters
    def get_id(self)->str:
        return self._id
    def get_name(self)->str:
        return self._name

    def get_balance(self)-> 'Balance':
        return self._balance
    
    