#let's make banking system
account = {
    "name": " ",
    "balance": 0,
    "history": []
}

#creating account
def create_account():
    name = input("Enter your account name: ")
    account["name"] = name
    print("Account created successfully!")

#Function to check balance
def check_balance():
    print("=========Account Info==========")
    print("Account Holder = ", account["name"])
    print("Account Balance = ", account["balance"])

#deposit money
def deposit_money():
    amount = int(input("Enter deposit amount: "))
    if amount >= 0:
        account["balance"] += amount
        account["history"].append(f"Amount deposited Rs. {amount}")
        print("Amount deposited successfully!")
    else:
        print("Enter Valid Amount!")

# Function to withdraw money
def withdraw_money():
    amount = int(input("Enter withdrawal amount: "))
    if amount <= 0:
        print("Please enter a valid amount!")
    elif amount <= account["balance"]:
        account["balance"] -= amount
        account["history"].append(f"Withdrawn Rs. {amount}" )
        print("Money withdrawn successfully!")
    else:
        print("Insufficient balance!")


# Function to show transaction history
def transaction_history():
    if len(account["history"]) == 0:
        print("No transactions available!")
    else:
        print("\n========== TRANSACTION HISTORY ==========")
        for transaction in account["history"]:
            print(transaction)


# Main program
while True:
    print("\n========== SIMPLE BANKING SYSTEM ==========")

    print("1. Create Account")
    print("2. Check Balance")
    print("3. Deposit Money")
    print("4. Withdraw Money")
    print("5. Transaction History")
    print("6. Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        create_account()
    elif choice == "2":
        check_balance()
    elif choice == "3":
        deposit_money()
    elif choice == "4":
        withdraw_money()
    elif choice == "5":
        transaction_history()
    elif choice == "6":
        print("Thank you for using our banking system!")
        break
    else:
        print("Invalid choice! Try again.")


