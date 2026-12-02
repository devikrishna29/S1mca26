class BankAccount:
    def __init__(self,accno,name,acc_type,balance):
        self.accno = accno
        self.name = name
        self.acc_type = acc_type
        self.balance=balance
    def deposit(self,amount):
        self.balance = self.balance + amount
        print("Deposited Amount:",amount)
    def withdraw(self,amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
            print("Withdrawn amount:",amount)
        else:
            print("Insufficient balance")
    def display(self):
        print("Account Number:",self.accno)
        print("Name:",self.name)
        print("Account Type:",self.acc_type)
        print("balance:",self.balance)
obj = BankAccount(101,"Anu","Savings",5000)
obj.display()
obj.deposit(2000)
obj.withdraw(1000)
obj.display()
    
