menu = {
    "Burger": 149,
    "Pizza": 249,
    "Pasta": 199,
    "French Fries": 99,
    "Sandwich": 129,
    "Momos": 119,
    "Paneer Tikka": 229,
    "Biryani": 249,
    "Masala Dosa": 139,
    "Chole Bhature": 159,
    "Manchurian": 179,
    "Noodles": 169,
    "Cold Coffee": 129,
    "Ice Cream": 89,
    "Gulab Jamun": 79
}

cart = {}
total=0

print("---------------MENU------------------")
for key , value in menu.items():
    print(f"{key:20}: ${value:.2f}")
print("-------------------------------------")

while True:
    food=input("What would you like to eat (q to quit! ): ")
    if food.lower() == 'q':
        break
    elif food in menu.keys():
        number = int(input(f"How many {food} do you want to order ? "))
        cart[food] = number
    else:
        print("Please order an item which is present in the menu!!")

print()
print("The items that you have ordered are:")
print("---------------ORDER----------------")
for food, number in cart.items():
    print(f"{food:20} : {number}")
print("------------------------------------")

for food, number in cart.items():
    total= total + int(menu[food]) * number

print()
print(f"Your Total amount payable is {total}")




