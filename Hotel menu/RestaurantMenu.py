# Define the menu of the restaurant
menu = {
    'Pizza': 150,
    'Burger': 90,
    'Nachos': 50,
    'Coleslaw': 60,
    'Tea': 20,
    'IceCoffee': 40,
}

# Greet
print("Welcome To Lisa's Restaurant")
print("Pizza: usd150\nBurger: usd90\nNachos: usd50\nColeslaw: usd60\nTea: usd20\nIceCoffee: usd40")

order_total = 0

# First item
item_1 = input("Enter the name of the item you want to order = ")
if item_1 in menu:
    order_total += menu[item_1]  # Add price to total
    print(f"Your item {item_1} has been added to your cart")
else:
    print(f"Ordered item {item_1} is not available yet!")

# Second item (optional)
another_order = input("Do you want to add another item? (Yes/No) ")
if another_order == "Yes":
    item_2 = input("Enter the name of second item = ")
    if item_2 in menu:
        order_total += menu[item_2]  # Fixed: Now correctly adds the price
        print(f"Your item {item_2} has been added to your cart")
    else:
        print(f"Ordered item {item_2} is not available!")

# Display total
print(f"The total amount of items to pay is {order_total}")