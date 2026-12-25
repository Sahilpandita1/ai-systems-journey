
class Animal:
    def __init__(self,name):
        self.name = name
        self.is_alive = True

    def eat(self):
        print(f"{self.name} is eating.")

    def sleep(self):
        print(f"{self.name} is sleeping.")

    def running(self):
        print(f"{self.name} is running.")

class Dog(Animal):

    def speak(self):
        print("Woof!!!")

class Cat(Animal):

    def speak(self):
        print("meow!!!")

class Mouse(Animal):
    def speak(self):
        print("Squeek!!!")

dog = Dog("Scooby Doo")
cat = Cat("Garfield")
mouse = Mouse("Mickey")


print(f"The name of my dog is {dog.name} and  the sound it makes is ")
print(f"The name of my dog is {cat.name} and  the sound it makes is {cat.speak()}")
print(f"The name of my dog is {mouse.name} and  the sound it makes is {mouse.speak()}")