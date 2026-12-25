class Animal:
    alive = True

class Dog(Animal):
    def speak(self):
        print("I am dog.")
        print("Woof!!")

class Cat(Animal):
    def speak(self):
        print("I am cat.")
        print("Meow!!")

class Car():
    alive = True

    def speak(self):
        print("I am car!")
        print("Honk!!")

animals = [Car(), Dog(), Cat()]
for animal in animals:
    animal.speak()
    print(animal.alive)

