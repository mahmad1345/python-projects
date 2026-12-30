#List to store product information
products = []

#Adding product
def add_product():
    name = input("Enter name of Product:")
    price = float(input("Enter price of the product:"))
    quantity = int(input("Enter quantity of product:"))

    #storing info of product in dict
    product = {
        "name": name,
        "price": price,
        "quantity": quantity
    }

    products.append(product)
    print("Product added successfully!")

#Function to view all products
def view_products():
    if len(products) == 0:
        print("Inventory is empty!")
    else:
        print("\n=======Product Information========")
        for product in products:
            print("Name:", product["name"])
            print("Price:", product["price"])
            print("Quantity:", product["quantity"])
            print("-----------------------")

#Search for a product
def Search_product():
    name = input(("Enter name of product:"))
    if name.lower() == product["name"].lower():
        print("Product Found")
        print("Name: ", product["name"])
        print("Price:", product["price"])
        print("Quantity:", product["quantity"])
        return
    else:
        print("Product not found!")

#Update Quantity function
def update_quantity():
    name = input("Enter product name: ")

    for product in products:
        if product["name"].lower() == name.lower():
            new_quantity = int(input("Enter new quantity: "))
            product["quantity"] = new_quantity
            print("Quantity updated successfully!")
            return
    else:
        print("Product not found!")

# Function to delete a product
def delete_product():
    name = input("Enter product name to delete: ")
    for product in products:
        if product["name"].lower() == name.lower():
            products.remove(product)
            print("Product deleted successfully!")
            return
        else:
            print("Product not found!")

# Main program
while True:
    print("\n===== INVENTORY MANAGER =====")
    print("1. Add Product")
    print("2. View Products")
    print("3. Search Product")
    print("4. Update Quantity")
    print("5. Delete Product")
    print("6. Exit")

    choice = input("Enter choice (1 - 6)")

    if choice == "1":
        add_product()
    elif choice == "2":
        view_products()
    elif choice == "3":
        Search_product()
    elif choice == "4":
        update_quantity()
    elif choice == "5":
        delete_product()
    elif choice == "6":
        print("Thank you for using Inventory Manager!")
        break
    else:
        print("Invalid choice! Please try again.")

