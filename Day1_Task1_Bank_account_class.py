class InsufficientFundsError(Exception):
    pass


class Account:


    def __init__(self, owner, balance=0):
        self.owner= owner
        self.balance =balance


    def deposit(self,amount):
        self.balance += amount
        print(self.owner,"deposited", amount, "balance->",self.bal)

    def withdraw(self,amount):
        try:
            if amount > self.balance:
                raise InsufficientFundsError(
                    f"Insufficient funds: balance {self.balance}, requested {amount}"
                )

            self.balance -= amount
            print(f"{self.owner} withdrew {amount} -> balance {self.balance}")

        finally:
            print("Transaction finished")
        
        
        

    def show(self):
        print(f"Owner: {self.owner}, Balance: {self.balance}")

a1 = Account("Arun", 1000)
a1.deposit(500)

try:
    a1.withdraw(2000)
except InsufficientFundsError as e:
    print("Error:", e)

a1.show()

