print("=========== Smart Wallet ===========")
balance = 0

goal = 0
transaction_history = []
while True:
    print(f"Balance : {balance}\nGoal:{goal}\nRemaining : {goal-balance}")
    print("""
    [1] Add income
    [2] Add expense
    [3] Show balance
    [4] Set goal
    [5] Transaction history
    [6] Exit""")

    choose = int(input("Choose from 1 to 6: \n"))
    if choose == 1 :
        added_money = int(input("Enter the Amount: "))
        balance += added_money
        label= input("Enter the reason of income").strip().lower()
        transaction_history.append(["Income",added_money,label])
        print(f"Your balance is Updated to: {balance}")

    elif choose == 2 :
        
        expensed_money = input("Enter the Amount: ")
        while not expensed_money.isdigit() :
            expensed_money = input("Enter the Amount in whole number : ")
        if (int(expensed_money) <= balance)and (int(expensed_money) > 0):
            balance -= int(expensed_money)
            print(f"Your balance is Updated to: {balance}")
            label = input("Enter the reason of expense").strip().lower()
            transaction_history.append(["Expense",int(expensed_money),label])
        else :
            print("You can't expense this amount")

    elif choose == 3 :
        print(f"Your balance is: {balance}")

    elif choose == 4 :
        goal = int(input("Enter Your Goal: "))
    elif choose == 5:
        total_income = 0
        total_expense = 0
        if len(transaction_history) == 0 :
            print("No transactions yet")
        else:    
            for i in range(len(transaction_history)):
                if transaction_history[i][0] == "Income":
                    total_income += transaction_history[i][1]
                else:
                    total_expense += transaction_history[i][1]
                print(f"""Type: {transaction_history[i][0]}\n
                    Amount: {transaction_history[i][1]}\n
                    Reason: {transaction_history[i][2]}\n
                    ----------------""")
            print(f"""Total Income: {total_income}\n
                    Total Expense: {total_expense}\n
                    Current Balance: {total_income - total_expense}\n
                    ----------------""")

    question = input("Do you want to make another process? y/n\n").lower().strip()
    while question != "y" and question != "n":
        question = input("Enter y or n only\n").lower().strip()
    if question == "n":
        print("Thank you 😊")
        break
