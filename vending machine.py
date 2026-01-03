# -*- coding: utf-8 -*-
"""
Created on Sat Jan  3 17:17:45 2026

@author: Amiel
"""

denominations = [10.00, 5.00, 1.00, 0.50, 0.25]

##----------------------------
#Vending machine program
#----------------------------
# this is the vending machines list of items 
# this stores all the times that are grouped together by each category(chips, soda, chocolate, and etc.) 
#----------------------------

Vending_Machine = {
    "Chips": {
        "1": {"name": "Lays Classic Chips", "price": 1.75, "stock": 6},
        "2": {"name": "Lays BBQ Chips", "price": 1.75, "stock": 5},
        "3": {"name": "Doritos Nacho Cheese", "price": 2.25, "stock": 5},
        "4": {"name": "Pringles", "price": 2.50, "stock": 4},
    },
    "Soda": {
        "5": {"name": "Pepsi", "price": 2.00, "stock": 6},
        "6": {"name": "Coca-Cola", "price": 2.00, "stock": 6},
        "7": {"name": "Sprite", "price": 2.00, "stock": 5},
        "8": {"name": "Fanta", "price": 2.00, "stock": 5},
    },
    "Chocolate": {
        "9": {"name": "KitKat Bar", "price": 2.50, "stock": 4},
        "10": {"name": "Snickers Bar", "price": 2.50, "stock": 4},
        "11": {"name": "Twix Bar", "price": 2.50, "stock": 4},
        "12": {"name": "M&M's", "price": 2.50, "stock": 4},
    },
    "Water": {
        "13": {"name": "Aquafina Water", "price": 1.50, "stock": 8},
        "14": {"name": "Evian Water", "price": 1.75, "stock": 6},
    }
}

#--------------------------
#this defines the bills and coins aavailable for returning change
#the denominations are for calculating the combinations of coins and bills if there is any change 
#----------------------------

cart = []
total = 0.0

#----------------------------
#this will help show the menu
#----------------------------

print("WELCOME TO THE VENDING MACHINE")
#----------------------------------
# this will help the vending machine to keep loop until the user wants to exit the vending machine program
while True:
    print("\n========== MENU ==========")
#----------------------------
#this displays menu items by category
#--------------------   
    for category, items in Vending_Machine.items():
        print(f"\n{category}")
        for code, item in items.items():
            print(f"{code}: {item['name']} - AED {item['price']:.2f} (Stock: {item['stock']})")

    print("\n0 - Checkout & Exit")
#----------------------------  
#this gets the users input for selection
#----------------------------   
    choice = input("Select item number: ")

    if choice == "0":
        break

    selected_item = None
    for items in Vending_Machine.values():
        if choice in items:
            selected_item = items[choice]
            break
#----------------------------
#Checking of the Stock in the Vending machine
#----------------------------
    if not selected_item:
        print("Invalid selection.")
        continue

    if selected_item["stock"] <= 0:
        print("Item out of stock.")
        continue
#----------------------------
#this is to dispense the item
#----------------------------
    cart.append(selected_item)
    total += selected_item["price"]
    selected_item["stock"] -= 1
    print(f"{selected_item['name']} added to cart.")

if not cart:
    print("No items selected.")
    exit()

print("\nFINAL BILL")
for item in cart:
    print(f"{item['name']} - AED {item['price']:.2f}")
print(f"Total: AED {total:.2f}")

money = float(input("Insert money: AED "))
if money < total:
    print("Insufficient funds. Transaction cancelled.")
    exit()

change = round(money - total, 2)
#----------------------------
#this will return the change if there is
#----------------------------
if change > 0:
    print("Returning change:")
    for d in denominations:
        count = int(change // d)
        if count:
            print(f"AED {d:.2f} x {count}")
            change = round(change - d * count, 2)
else:
    print("Exact amount received.")
#----------------------------
#this will means that the transaction has been completed
print("Thank you for using the vending machine!")
13