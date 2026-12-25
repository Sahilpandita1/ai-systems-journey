class Shape:
    def __init__(self, color , is_filled):
        self.color = color
        self.is_filled = is_filled

    def describe(self):
        print(f"It is {self.color} and {'filled' if self.is_filled else 'not filled'}")
class Circle(Shape):
    def __init__(self, color ,  is_filled , radius):
        super().__init__(color , is_filled)
        self.radius = radius

    def describe(self):
        super().describe()
        print(f"The area of the circle is {3.14 * self.radius} cm2s")

class Triangle(Shape):
    def __init__(self, color, is_filled , width , height ):
        super().__init__(color , is_filled)
        self.width = width
        self.height = height

    def describe(self):
        super().describe()
        print(f"The area of the rectangle is {.5 * self.height * self.width} cm2")


class Square(Shape):
    def __init__(self, color, is_filled , width  ):
        super().__init__(color , is_filled)
        self.width = width





circle = Circle(color = "red" , is_filled = True, radius=5)
square = Square(color= "blue", is_filled=False , width=10)
triangle = Triangle(color= "green", is_filled=True , width=10, height=5)


print(circle.radius)
print(square.width)
print(triangle.height)

circle.describe()
square.describe()
triangle.describe()