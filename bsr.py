# Simple Business Stock Record System

stock = {}


def add_product():
    name = input("Enter product name: ").strip()

    if name in stock:
        print("Product already exists.")
        return

    quantity = int(input("Enter quantity: "))
    price = float(input("Enter price: "))

    stock[name] = {
        "quantity": quantity,
        "price": price 
    }

    print("Product added successfully!")


def view_stock():
    if not stock:
        print("No products in stock.")
        return

    print("\n--- STOCK RECORD ---")

    for name, details in stock.items():
        print(
            f"Product: {name} | "
            f"Quantity: {details['quantity']} | "
            f"Price: ₦{details['price']:.2f}"
        )


def add_stock():
    name = input("Enter product name: ").strip()

    if name not in stock:
        print("Product not found.")
        return

    quantity = int(input("Enter quantity to add: "))
    stock[name]["quantity"] += quantity

    print("Stock updated successfully!")
 

def sell_product():
    name = input("Enter product name: ").strip()

    if name not in stock:
        print("Product not found.")
        return

    quantity = int(input("Enter quantity sold: "))

    if quantity > stock[name]["quantity"]:
        print("Not enough stock available.")
        return

    stock[name]["quantity"] -= quantity

    print("Sale recorded successfully!")


def search_product():
    name = input("Enter product name to search: ").strip()

    if name in stock:
        print("\nProduct found!")
        print(f"Name: {name}")
        print(f"Quantity: {stock[name]['quantity']}")
        print(f"Price: ₦{stock[name]['price']:.2f}")
    else:
        print("Product not found.")


def low_stock():
    print("\n--- LOW STOCK ---")

    found = False

    for name, details in stock.items():
        if details["quantity"] <= 5:
            print(f"{name}: {details['quantity']} left")
            found = True

    if not found:
        print("No products are low in stock.")
        print(input("add stock"))


# Main menu
while True:
    print("\n===== BUSINESS STOCK SYSTEM =====")
    print("1. Add Product")
    print("2. View Stock")
    print("3. Add Stock")
    print("4. Sell Product")
    print("5. Search Product")
    print("6. Check Low Stock")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_product()

    elif choice == "2":
        view_stock()

    elif choice == "3":
        add_stock()

    elif choice == "4":
        sell_product()

    elif choice == "5":
        search_product()

    elif choice == "6":
        low_stock()

    elif choice == "7":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.") 