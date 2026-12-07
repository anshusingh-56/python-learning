balance = 5000
amount = int(input("Enter your amount: "))
select = input("1. Balance\n2. Deposit\n3. Withdraw\n4. Exit\n")

match select:
    case "1":
        print("Balance: ",balance)
    case "2":
        print("Current balance: ", balance + amount)
    case "3":
        print("Current balance: ", balance-amount if balance >= amount else "Insufficient amount")
    case "4":
        print("Exit")