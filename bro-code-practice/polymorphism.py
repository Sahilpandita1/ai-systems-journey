
from abc import ABC , abstractmethod

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

class Circle:
    def __init__(self,radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

class Triangle:
    def __init__(self,height, width):
        self.height = height
        self.width = width

    def area(self):
        return self.width * self.height * 0.5

class Square:
    def __init__(self,width):
        self.width = width

    def area(self):
        return self.width ** 2
    
class Pizza(Circle):
    def __init__(self,toppings, radius):
        super().__init__(radius)

shape1 = Shape()

print(shape1.area())

shapes = [Circle(5), Triangle(2,4), Square(4), Pizza("Pepproni",5)]

for shape in shapes:
    print(f"The area of {type(shape).__name__} is {shape.area()} cm2")