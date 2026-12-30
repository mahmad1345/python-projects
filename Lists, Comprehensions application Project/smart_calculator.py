
import math

# Making Functions

def sum(a, b):
    return a + b

def dif(a, b):
    return a - b

def mul(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error! Cannot divide by zero."
    else:
        return a / b

def power(a, b):
    return a ** b

def sq_root(a):
    if a < 0:
        return "Error! Cannot find square root of a negative number."
    else:
        return math.sqrt(a)


# Main Calculator Function

def calculator():

    while True:

        print("\n=====================")
        print("    Smart Calculator")
        print("=====================")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Power")
        print("6. Square Root")
        print("7. Exit")
        print("=====================")

        choice = input("Enter choice (1-7): ")

        if choice == "7":
            print("\nThank you for using Smart Calculator!")
            break

        if choice not in ["1", "2", "3", "4", "5", "6"]:
            print("Invalid choice! Try again.")
            continue

        try:

            # Square Root requires only one number

            if choice == "6":
                num = float(input("Enter number for square root: "))
                result = sq_root(num)

            else:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))

                if choice == "1":
                    result = sum(num1, num2)

                elif choice == "2":
                    result = dif(num1, num2)

                elif choice == "3":
                    result = mul(num1, num2)

                elif choice == "4":
                    result = divide(num1, num2)

                elif choice == "5":
                    result = power(num1, num2)

            print("\nResult:", result)

        except ValueError:
            print("Invalid input! Please enter numbers only.")


# Run the calculator

calculator()
