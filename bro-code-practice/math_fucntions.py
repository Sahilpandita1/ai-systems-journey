import math

radius = float(input("What is the radius of the circle ? "))

circumfrence = 2 * math.pi * radius
print(f"The circumefrence is {round(circumfrence,3)} cm")


area = math.pi * pow(radius, 2)
print(f"The area of the circle is {round(area,2)} cm2")

length = float(input("What is the legth of the triangle ? "))
height = float(input("What is the height of the triangle ? "))

hypotenuse = math.sqrt(pow(length,2) + height ** 2)
print(f"The hyp of the triangle is {round(hypotenuse,2)} cm")
