import json
import os

print("---Expense Tracker----")
expense = []

def save_expense():
    with open("expenses.json" , "w") as file:
        json.dump(expense,file)

def load_expense():
    global expense
    if os.path.exists("expenses.json"):
        with open("expenses.json" , "r") as file:
            expense = json.load(file)

def add_expense():
    name = input("Please Enter the name of Thing : ").capitalize()
    if name == "" or name.isdigit():
        print("∆Invalid name!! Please enter a valid item name..")
        return
    try:
        price = int(input("Please Enter the price of thing : "))
        if price <= 0:
            print("Price Cannot be zero..")
            return
    except ValueError:
        print("∆Invalid Price!! Please enter a number..")
        return
    add = {
        "Name": name,
        "Price": price
}
    
    expense.append(add)
    save_expense()
    print("Your Expense added Successfully")
#this function is used to veiw the exixting thing
def view_expense():
    if len(expense) == 0:
        print("No expense yet!!")            
    else:
        for item in expense:
            print(item["Name"],":", item["Price"])
#this function is used to show total of ammount.
def show_total():
    total = 0
    for items in expense:
        total += items["Price"]
    print("Your total Expense is :", total)
# this function is used to show menu and execute each operation
def view_menu():
    while True:
        print("1.Add Expense")
        print("2.View Expense")
        print("3.Show Total")
        print("4.Exit")
        user = input("Please Enter your Number : ")
        if user == "1":
            add_expense()
        elif user == "2":
            view_expense()
        elif user == "3":
            show_total()
        elif user == "4":
            print("You are Exiting Successfully!!")
            break
        else:
            print("∆Error Please enter the number correctly... ")
load_expense()
view_menu()
