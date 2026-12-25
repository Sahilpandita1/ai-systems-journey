import math


operation = input("Please enter what you want to do ? (+ *  -  / ): ")
num1 = float(input("Please enter the first number : "))
num2 = float(input("Please enter the second number : "))

if operation == '+':
    result =  num1+num2
    print(round(result))
elif operation == '-':
    result = num1-num2
    print(round(result))
elif operation == '*':
    result = num1*num2
    print(round(result))
elif  operation == '/':
    result = num1/num2
    print(round(result))
else:
    print("Please enter a valid Operation")

##Temperature Conversion

temperature = float(input("What is the temperature ? "))
unit = input("What is the unit of temperature ? Celsius(C) or Fahrenheit(F) ")

if unit.upper() == 'C':
    temp= (9/5 * temperature) + 32
    unit = "Fahrenheit"
elif unit.upper() == 'F':
    temp = (temperature - 32) * 5/9
    unit = "Celsius"
else:
    print(f"{unit} is not a valid unit of a measurement!")

print(f"The temperature is {temp} {unit}")





