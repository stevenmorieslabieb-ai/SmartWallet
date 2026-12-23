import json
from pathlib import Path
data_path = Path.home() / "SmartWallet_data.json"
print("=========== Smart Wallet ===========")

try:
    with open(data_path, "r") as file:
        data = json.load(file)

except FileNotFoundError:
    data = {"Balance":0, "Goal": 0,"Transaction_history":[]}
balance = data["Balance"]
goal = data["Goal"]
transaction_history = data["Transaction_history"]
while True:
    print(f"Balance : {balance}\nGoal:{goal}\nRemaining : {max(goal-balance,0)}")
    print("""
    [1] Add income
    [2] Add expense
    [3] Show balance
    [4] Set goal
    [5] Transaction history
    [6] Exit""")
    while True :
        try:
            choose = int(input("Choose from 1 to 6: \n"))
            if 1 <= choose <= 6:
                break
            else:
                print("Enter number between 1,6")
        except ValueError:
            print("Please enter a valid number")
    if choose == 1 :
        
        while True:
            try:
                added_money = int(input("Enter the Amount: "))
                if added_money > 0:
                    break
                else:
                    print("Enter a positive number")
            except ValueError:
                print("Enter a positive number ")
        balance += added_money
        label= input("Enter the reason of income: ").strip().lower()
        transaction_history.append(["Income",added_money,label])
        print(f"Your balance is Updated to: {balance}")

    elif choose == 2 :
        if balance > 0:
            while True:
                try:
                    expensed_money = int(input("Enter the Amount: "))
                    if expensed_money > 0 and expensed_money <= balance:
                        break
                    else:
                        print("Invalid amount or insufficient balance")
                except ValueError:
                    print("Please enter valid number")
            balance -= int(expensed_money)
            print(f"Your balance is Updated to: {balance}")
            label = input("Enter the reason of expense").strip().lower()
            transaction_history.append(["Expense",int(expensed_money),label])
        else:
            print("You don't have money")


    elif choose == 3 :
        print(f"Your balance is: {balance}")

    elif choose == 4 :
        
        while True:
            try:
                goal = int(input("Enter Your Goal: "))
                if goal > 0:
                    break
                else:
                    print("Enter a positive number")
            except ValueError:
                print("Enter a positive number ")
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
                print(f"""Type: {transaction_history[i][0]}\nAmount: {transaction_history[i][1]}\nReason: {transaction_history[i][2]}\n----------------""")
            print(f"""Total Income: {total_income}\nTotal Expense: {total_expense}\nCurrent Balance: {total_income - total_expense}\n----------------""")
    elif choose == 6:
        break

    question = input("Do you want to make another process? y/n\n").lower().strip()
    while question != "y" and question != "n":
        question = input("Enter y or n only\n").lower().strip()
    if question == "n":
        print("Thank you 😊")
        break

data = {
    "Balance":balance,
    "Goal":goal,
    "Transaction_history":transaction_history}

with open(data_path, "w") as file:
    json.dump(data,file)