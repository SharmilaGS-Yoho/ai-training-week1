class InsufficientFundsError(Exception):
    pass

class Account:
    
    def __init__(self, owner, balance=0):
            self.owner= owner
            self.balance =balance
    
    
    def deposit(self,amount):
            self.balance += amount

   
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
    def __str__(self):
        return f"Owner: {self.owner}, Balance: {self.balance}"


class SavingsAccount(Account):
       def __init__(self, owner, balance=0):
              super().__init__(owner,balance)
              self.min_balance = 500
       def withdraw(self, amount):
               if self.balance - amount < self.min_balance:
                     raise InsufficientFundsError(f"Insufficient funds: balance {self.balance}, requested {amount}")
               self.balance -= amount
               print(f"{self.owner} withdrew {amount} -> balance {self.balance}")

a2 = SavingsAccount("Priya",1500)

try:
      a2.withdraw(1200)
except InsufficientFundsError as e:
    print("Error:", e)


try:
      a2.withdraw(800)
except InsufficientFundsError as e:
    print("Error:", e)


print(isinstance(a2, Account))


                          

                                  
                      
                      
        