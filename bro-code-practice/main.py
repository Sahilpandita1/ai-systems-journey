print("Hello World")

first_name = "Bro"
print(first_name)

print(f"My Name is {first_name}")


is_online = True

if is_online:
    print(f"{first_name} you are online ")
else:
    print("You are not online")


age=0
gpa=3.8
name="Shravya"
is_student="True"

test = bool(gpa)
print(test)


name = input("What is your name ?")
age =  input("What is your age ?")

age = int(age) + 1

print(f"Hi {name}!")
print("Happy Birthday !")
print(f"Your are {age} years old! ")

length = float(input("What is the length of rectangle ?"))
breadth = float(input("What is the length of rectangle ? "))

area = length * breadth

print(f"Area of the rectangle is {area}")

import math

radius = float(input("What is the radius of the circle ?"))

circumfrence = 2 * math.pi * radius
print(f"The circumefrence is round({circumfrence},3)")