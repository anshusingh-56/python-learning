# Custom Bank Module

bankName = "hmara bank"
esdate = 2012

def withdraw(balance, amount):
    if amount > balance:
        print("Insufficient Balance !!!")
    else:
        print("Withdraw successful ...", balance - amount)
        return balance - amount

def deposit(balance, amount):
    print("Deposit amount ...", balance + amount)
    return balance + amount
