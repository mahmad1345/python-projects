# Expense Tracker
expenses = []

# Function to add expense
def add_expense():
    name = input("Enter expense name: ")
    amount = float(input("Enter expense amount: "))
    category = input("Enter expense category: ")

    expense = {
        "name": name,
        "amount": amount,
        "category": category
    }
    expenses.append(expense)
    print("Expense added successfully!")

# Function to view expenses
def view_expenses():
    if len(expenses) == 0:
        print("No expenses found!")
    else:
        for expense in expenses:
            print("\nName:", expense["name"])
            print("Amount:", expense["amount"])
            print("Category:", expense["category"])

# Function to calculate total expenses
def total_expenses():
    total = 0
    for expense in expenses:
        total = total + expense["amount"]
    print("Total Expenses:", total)

# Function to search expenses
def search_expense():
    category = input("Enter category to search: ")
    found = False
    for expense in expenses:
        if expense["category"].lower() == category.lower():
            print(expense["name"], "-", expense["amount"])
            found = True

    if found == False:
        print("No expense found in this category!")

# Function to delete expense
def delete_expense():
    name = input("Enter expense name to delete: ")
    for expense in expenses:
        if expense["name"].lower() == name.lower():
            expenses.remove(expense)
            print("Expense deleted successfully!")
            return

    print("Expense not found!")

# Main program
while True:
    print("\n====== EXPENSE TRACKER ======")

    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Search Expense")
    print("5. Delete Expense")
    print("6. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expenses()
    elif choice == "4":
        search_expense()
    elif choice == "5":
        delete_expense()
    elif choice == "6":
        print("Thank you for using Expense Tracker!")
        break
    else:
        print("Invalid choice! Try again.")