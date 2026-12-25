## Shopping Cart Program


foods=[]
prices=[]
total=0

while True:
    food=input("Please enter the food item (q to quit): ")
    if food.lower() == "q":
        break
    else:
        price = float(input("Please enter the price of the food item: "))
        print(f"The price of {food} is ${price}")
        foods.append(food)
        prices.append(price)

print("-------YOUR CART-------")

for food in foods:
    print(food, end=" ")
    print()

for price in prices:
    total += price

print("\n")
print(f"Your total is {total}")