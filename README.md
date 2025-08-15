# Restaurant-Menu
A simple Python program that simulates a restaurant ordering system, allowing customers to select items from a menu and calculate their total bill.

## Features

- Displays available menu items with prices
- Allows ordering multiple items
- Calculates total bill amount
- Handles invalid item selections gracefully.
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Example output:
Welcome To The Restaurant
Pizza: usd150
Burger: usd90
Nachos: usd50
Coleslaw: usd60
Tea: usd20
IceCoffee: usd40

Enter the name of the item you want to order = Pizza
Your item Pizza has been added to your cart
Do you want to add another item? (Yes/No) Yes
Enter the name of second item = Tea
Your item Tea has been added to your cart
The total amount of items to pay is 170

-------------------------------------------------------------------------------------------------------------------------------------------------------------

# Improvement Suggestions:
Consider adding these enhancements to your project:

1. Multiple Items: Allow ordering more than 2 items using a while loop.
2. Quantity Selection: Let users specify quantities for each item.
3. Receipt Generation: Create a formatted receipt with itemized list.
4. Menu Categories: Separate food and drinks into different categories.
5. Tax Calculation: Add tax percentage to the final bill.
 ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Example improvement to allow unlimited items:
order_total = 0
continue_ordering = True

print("Welcome To Lisa's Restaurant")
print("Menu:")
for item, price in menu.items():
    print(f"{item}: usd{price}")

while continue_ordering:
    item = input("Enter the name of the item you want to order (or 'Done' to finish): ")
    if item == 'Done':
        continue_ordering = False
    elif item in menu:
        order_total += menu[item]
        print(f"Your item {item} has been added to your cart")
    else:
        print(f"Ordered item {item} is not available!")

print(f"The total amount of items to pay is {order_total}")

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
