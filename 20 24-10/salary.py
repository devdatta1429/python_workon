from bank import BankAccount  

class SalaryAccount(BankAccount) :
    INTREST_RATE = 0.03
##    def __init__(self, name, balance, phno):
##        super().__init__(name, balance)
##        self.phno = phno

    def deposit(self, amount):
        super().deposit(amount)
    def withdraw(self, amount):
        super().withdraw(amount)

s1=SalaryAccount("dev",5000)
