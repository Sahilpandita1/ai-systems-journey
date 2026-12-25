def add(*args):
    total=0
    for arg in args:
        total += arg
    return total


sum = add(1,2,3,4,5)
print(sum)

def address(*args, **kwargs):
    for arg in args:
        print(arg, end = " ")
    print()

    print(kwargs.get('City'))
    print()

    for key,value in kwargs.items():
        print(f"{key}: {value} , ", end = " ")

address("Mrs", "Shravya", "Pandey" , Flat_no ='F1-607', Street='Rohan Abhilash Road', City = 'Pune' , State = 'Mahrashtra')

