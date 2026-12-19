from user import User
class Transaction:
    def __init__(self,from_user:'User',to_user: 'User',amount: float):
        self._from=from_user
        self._to=to_user
        self._amount=amount



    def get_payer(self)-> User:
        return self._from

    def get_payee(self)-> User:
        return self._to

    def get_amount(self)-> float:
        return self._amount
    