class Person:
    def __init__(self,  age):
        self.__age = age

    def set_age(self, age):
        if age < 0:
            raise ValueError('возраст не может быть отрицательным')
        else:
            self.__age = age

    def get_age(self):
        return self.__age



p = Person(18)
print(p.get_age())
p.set_age(25)
print(p.get_age())


try:
    p.set_age(-5)
except ValueError :
    print("Ошибка")





class Animal:
    def __init__(self, name):
        self.name = name

    def Speak(self):
        return "I am an animal"

class Dog(Animal):
    def Speak(self):
        return "Woof"
class Cat(Animal):
    def Speak(self):
        return "Meow"

dog = Dog('doaks')
cat = Cat("eliot")

print(dog.name, dog.Speak())
print(cat.name, cat.Speak())



class Vehicle:
    def move(self):
        return "Vehicle is moving"

class Car(Vehicle):
    def move(self):
        return "Car is driving"

class Bicycle(Vehicle):
    def move(self):
        return "Bicycle is pedaling"

def move(vehicle):
    return vehicle.move()


car = Car()
bike = Bicycle()

print(move(car))
print(move(bike))



from abc import ABC, abstractmethod
import math

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

rect = Rectangle(10, 5)
circle = Circle(7)

print(rect.area())
print(round(circle.area(), 2))


















