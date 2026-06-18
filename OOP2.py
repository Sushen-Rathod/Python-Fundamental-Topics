#Abstraction,Encapsulation
class Account:
    def __init__(self, bal, acc_no):
        self.acc_no=acc_no
        self.balance = bal

    def total_balance(self):
        return self.balance

    def debit(self,amount):
        self.balance -= amount
        print('amount debited',amount)
        print('your balance is:',self.balance)



    def credit(self,amount):
        self.balance += amount
        print('amount credited', amount)
        print('your balance is:', self.balance)

acc1=Account(0,1234)
acc1.credit(10000)
acc1.debit(300)
acc1.credit(500)
