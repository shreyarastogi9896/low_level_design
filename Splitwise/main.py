from splitwise_service import SplitwiseService
from expense import Expense
from split_strategy import EqualSplitStrategy


def main():
    service=SplitwiseService.get_instance()

    
    alice=service.add_user("Alice", "alice@gmail.com")
    bob=service.add_user("Bob", "bob@gmail.com")
    charlie=service.add_user("Charlie", "charlie@gmail.com")

    
    group=service.add_group("Goa Trip", [alice, bob, charlie])

    builder=Expense.ExpenseBuilder()
    builder.set_id("E1")
    builder.set_description("Hotel Booking")
    builder.set_amount(3000)
    builder.set_paid_by(alice)
    builder.set_participants([alice, bob, charlie])
    builder.set_split_strategy(EqualSplitStrategy())

    expense=builder.build()


    service.create_expense(builder)

   
    print("BALANCES BEFORE SIMPLIFICATION")
    service.show_balance(alice.get_id())
    service.show_balance(bob.get_id())
    service.show_balance(charlie.get_id())


    transactions=service.simplify_group_debts(group.get_id())

    print("SUGGESTED SETTLEMENT TRANSACTIONS")
    for txn in transactions:
        print(txn.get_payer().get_name(),"pays",txn.get_payee().get_name(),txn.get_amount())

    
    print("EXECUTING TRANSACTIONS")
    for txn in transactions:
        service.settle_up(txn.get_payer().get_id(),txn.get_payee().get_id(),txn.get_amount())

    
    print("BALANCES AFTER SETTLEMENT")
    service.show_balance(alice.get_id())
    service.show_balance(bob.get_id())
    service.show_balance(charlie.get_id())


if __name__ == "__main__":
    main()
