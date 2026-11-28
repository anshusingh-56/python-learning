# Import complete module
import Bank

Bank.deposit(10000, 1500)
Bank.withdraw(5000, 1500)
Bank.withdraw(5000, 10000)


# Using variable
ball = 5000

ball = Bank.deposit(ball, 200)
print("Ball after deposit", ball)

ball = Bank.withdraw(ball, 200)
print("Ball after withdraw", ball)


# Import module with alias
import Bank as b1

b1.deposit(10000, 1500)
b1.withdraw(5000, 1500)

print("Bank Name", b1.bankName)
print("Establist Date", b1.esdate)


# Import specific functions
from Bank import deposit, withdraw

deposit(1200, 300)
withdraw(4000, 526)
Added custom module import examples
