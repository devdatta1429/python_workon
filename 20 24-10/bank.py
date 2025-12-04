from abc import ABC,abstractmethod

class BankAccount(ABC):
    INTEREST_RATE = 0.04

    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
        self.transactions = [f'Initial deposit is {balance}']

    @abstractmethod
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount should be greater than zero")  
        self.balance += amount
##        print(f"After deposit: balance = {self.balance}")
        self.transactions.append(f'amount is deposited{amount}')

    @abstractmethod
    def withdraw(self,amount):
        if amount>self.balance:
            raise ValueError('insufficient fund')
        self.balance-=amount
        self.transactions.append(f'amount is withdraw {amount}')


    def transfer(self, receiver, amount):
        self.withdraw(amount)
        self.transactions.append(f"Transferred {amount} to {receiver.name}")
        receiver.deposit(amount)
        receiver.transactions.append(f"Received {amount} from {self.name}")

    def roi(self):
        interest_amount = self.balance * self.__class__.INTEREST_RATE
        self.deposit(interest_amount)
        self.transactions.append("Interest amount deposited")

    def statement(self):
        for transaction in self.transactions:
            print(transaction)
        print('*' * 50)
        print(f'Total current balance is {self.balance}')


class SalaryAccount(BankAccount):
    INTEREST_RATE = 0.05

    def __init__(self, name, balance, phno):
        super().__init__(name, balance)
        self.phno = phno

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount should be greater than zero")
        self.balance += amount
        self.transactions.append(f'Amount deposited: {amount}')

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError('Insufficient funds')
        self.balance -= amount
        self.transactions.append(f'Amount withdrawn: {amount}')
##

## Example usage
##s1 = SalaryAccount("Dev", 5000, 7666386594)
##s2 = SalaryAccount("Anna", 4000, 9876543210)
##
##s1.deposit(1000)
##s1.withdraw(500)
##s1.transfer(s2, 700)
##s1.roi()
##s1.statement()
##s2.statement()
