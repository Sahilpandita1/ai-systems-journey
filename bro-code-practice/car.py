
class Car:

    def __init__(self,model , color ,  year, for_sale):
        if for_sale == "No" or for_sale == "0":
            sale_status = False
        elif for_sale == "Yes" or for_sale == "1":
            sale_status = True
        else:
            sale_status = ""
        self.model = model
        self.color = color
        self.year = int(year)
        self.for_sale = sale_status

    def drive(self):
        print(f"You are driving a {self.color} color  {self.model} made in the year {self.year}.")

    def stop(self):
        print(f"Stop driving  the  {self.color} color {self.model} ")

car1 = Car("Mustang","Yellow",1924,"No")
car2 = Car("Dodger", "Blue", "1955", "Yes")
car3 = Car("Chevy", "Red", "1957", "No")

print(car1.for_sale)
car2.drive()
car2.stop()
