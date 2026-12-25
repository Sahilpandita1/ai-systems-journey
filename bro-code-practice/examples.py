numbers = [(1,2,3),
           (4,5,6),
           (7,8,9),
           ("*",0,"#")]

for item in numbers:
    for value in item:
        print(value,end = " ")
    print()


## list = [expression for value in iterable if condition (optional) ]

square_numbers = [ x**2 for x in range(1,11) if x%2 == 0 ]
print(square_numbers)

def day_of_the_week(day):
    match day:
        case 1:
            return "The day is Sunday"
        case 2:
            return "The day is Monday"
        case 3:
            return "The day is Tuesday"
        case 4:
            return "The day is Wednesday"
        case 5:
            return "The day is Thursday"
        case 6:
            return "The day is Friday"
        case 7:
            return "The day is Saturday"
        case _:
            return "Not a valid day"

print(day_of_the_week(1))
