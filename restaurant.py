from openpyxl.styles.builtins import title

menu = {
    "Burger" : 120,
    "Pizza" : 250,
    "Pasta" : 180,
    "Sandwich" : 150,
    "coffee" : 80,
    "Tea" : 40,
}

def show_menu():
    print("\n----------Menu----------")
    for item, price in menu.items():
        print(f"{item}: {price}")
    print("---------------------------")

def take_order():
    total = 0
    order ={}

    while True:
        item = input("Enter item name (or 'Done' to finish): ").title()
        if item == "Done":
            break

        if item in menu:
            quantity = int(input("Enter quantity: "))
            cost = menu[item] * quantity
            total = total + cost
            order[item] = quantity
            print(f"{item} added to order")
        else:
            print("item not available in menu")
    return order, total

def generate_bill(order, total):
    print("\n------ BILL ------")
    for item, qty in order.items():
        print(f"{item} x {qty} = ₹{menu[item] * qty}")
    print("------------------")
    print(f"Total Amount: ₹{total}")
    print("------------------")

def main():
    print("Welcome to Restaurant Management System")

    show_menu()
    order, total = take_order()

    if order:
        generate_bill(order, total)
        print("Thank you! Visit Again 😊")
    else:
        print("No items ordered.")

main()