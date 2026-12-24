import csv
import os
from datetime import datetime 

print("-----EXPENSE TRACKER-----")

file_name = "expenses.csv"
expenses = []
budget = 0

if not os.path.exists(file_name) or os.path.getsize(file_name) == 0:
    with open(file_name, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["day", "date", "item", "category", "amount"])

with open(file_name, "r", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader: 
        row["amount"] = float(row["amount"])
        expenses.append(row)
print(f"Loaded {len(expenses)} expenses from {os.path.abspath(file_name)}")        
def add_expense():
    while True:
        now = datetime.now()
        default_day = now.strftime("%A")
        default_date = now.strftime("%d-%m-%Y")
        day = input(f"\nEnter the day [Enter for {default_day}]: ").strip()
        if not day:
            day = default_day 
        date = input(f"enter the date [Enter for {default_date}]: ").strip()
        if not date:
            date = default_date
        item = input("\nwhat did you spend on?")
        category = input("\nCategory (e.g. food, transport): ").strip().lower()
        while True: 
            try: 
                amount = float(input("\nHow much? $"))
                if amount <= 0:
                    print("Amount must be more than zero")
                    continue
                break 
            except ValueError: 
                print("Please enter a number")

        expense = {
            "day" : day,
            "date" : date,
            "item" : item,
            "category" : category, 
            "amount" : amount
        }

        expenses.append(expense)
        check_budget()

        print("\nExpense recorded!")
        print("Day: ", day)
        print("Date: ", date)
        print("Item:", item)
        print("Category:", category)
        print("Amount: $", amount)

        with open(file_name, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([day, date, item, category, amount])

        another = input("\nDo you want to add another expense?: ")

        if another.strip().lower() not in ("yes", "y"):
            break

def view_all_expenses():
    print("\n------------EXPENSES------------")
    if not expenses:
        print("No expenses recorded yet!")
        return
    total = 0
    for expense in expenses:
        print(
            f"{expense['day']} | {expense['date']} | {expense['item']} | "
            f"{expense['category']} | ${expense['amount']:.2f}"
        )
        total += expense["amount"]

    print("----------")
    print(f"TOTAL: ${total:.2f}")

def search_by_day():
    while True:
        search_day = input("\nWhich day do you want a total for?")
        day_total = 0
        found = False

        print(f"\n----------", search_day.strip().upper(), "----------")
        for expense in expenses:
            if expense["day"].strip().lower() == search_day.lower():
                print(f"{expense['date']} | {expense['item']} | ${expense['amount']:.2f}")
                day_total += expense["amount"]
                found = True 

        if found:
            print("----------")
            print(f"TOTAL for {search_day.strip().lower()}: ${day_total:.2f}")
        else:
            print("No expense found for that day")

        again = input("\nCheck another day? (yes/no): ").strip().lower()
        if again not in ("yes", "y"):
            break 

def search_by_category():
    search_category = input("\nWhich category do you want a total for? ")
    category_total = 0
    found = False

    print("\n----------", search_category.strip().upper(), "----------")
    for expense in expenses:
        if expense["category"].strip().upper() == search_category.strip().upper():
            print(expense["date"], "|", expense["item"], "| $", expense["amount"])
            category_total = category_total + expense["amount"]
            found = True
    if found: 
        print("----------")
        print("TOTAL for", search_category.strip().lower(), ": $", round(category_total, 2))
    else:
        print("No expenses found for that category")

def set_budget():
    global budget 
    while True:
        try:
            amount = float(input("\nEnter your budget limit: $"))
            if amount <= 0:
                print("Budget must be more than zero!")
                continue
            budget = amount
            print(f"Budget set to ${budget:.2f}!")
            break
        except ValueError:
            print("Please enter a valid number.")

def check_budget():
    if budget <= 0:
        return 
    total_spent = sum(expense["amount"] for expense in expenses)
    percent = (total_spent/budget)*100
    filled = int(min(percent, 100) // 10)
    bar = "█" * filled + "-" * (10-filled)

    print(F"\nBudget status: [{bar}] {percent:.1f}%")
    print(f"Spent: ${total_spent:.2f} / ${budget:.2f}")

    if total_spent > budget: 
        over = total_spent - budget 
        print(f"⚠️ WARNING: You are OVER budget by ${over:.2f}!")
    elif percent >= 80:
        left = budget - total_spent 
        print(f"⚠️ Heads up! You've used {percent:.1f}% of your budget. Only ${left:.2f} left!")
    else:
        left = budget - total_spent
        print(f"✅ You're on track! ${left:.2f} remaining")

def spending_insights():
    print("\n---------- SPENDING INSIGHTS ----------")
    if not expenses:
        print("No expenses recorded yet.")
        return

    total_spent = sum(expense["amount"] for expense in expenses)
    average_expense = total_spent / len(expenses)

    biggest = max(expenses, key = lambda expense: expense["amount"])

    category_totals ={}
    for expense in expenses: 
        cat = expense["category"].strip().lower()
        category_totals[cat] = category_totals.get(cat, 0) + expense["amount"]
    top_category = max(category_totals, key = category_totals.get)
    top_category_amount = category_totals[top_category]
    print(f"Total Expenses Count : {len(expenses)}")
    print(f"Average Expense      : ${average_expense:.2f}")
    print(
        f"Biggest Purchase       : {biggest['item']} "
        f"(${biggest['amount']:.2f} on {biggest['date']})"
    )
    print(f"Top Spending Category: {top_category} (${top_category_amount:.2f})")

def undo_last_expense():
    if not expenses:
        print("\nNo expenses to undo!")
        return
    removed = expenses.pop()

    with open(file_name, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["day", "date", "item", "category", "amount"])
        for expense in expenses:
            writer.writerow([
                expense["day"],
                expense["date"],
                expense["item"],
                expense["category"],
                expense["amount"]
            ])
    print(f"\nUndid last expense: {removed['item']} (${removed['amount']:.2f})")

while True: 
    print("\n----- MAIN MENU -----")
    print("[1] Add Expense")
    print("[2] View All Expenses")
    print("[3] Search by Day")
    print("[4] Search by category")
    print("[5] Set / Check Budget")
    print("[6] Spending Insights")
    print("[7] Undo Last Expense")
    print("[8] Exit")

    choice = input("Choose an option (1-8): ").strip()
    if choice == "1":
        add_expense()
    elif choice == "2":
        view_all_expenses()
    elif choice == "3":
        search_by_day() 
    elif choice == "4":
        search_by_category()
    elif choice == "5":
        set_budget()
        check_budget()
    elif choice == "6":
        spending_insights()
    elif choice == "7":
        undo_last_expense()
    elif choice == "8":
        print("Goodbye!")
        break
    else:
        print("Invalid! Please enter a number between 1 and 8 inclusive.")    

