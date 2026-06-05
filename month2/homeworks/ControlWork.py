#1. Инкапсулиация
class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age

    def get_age(self):
        return self.__age

    def set_age(self, age):
        if age > 0 and age < 120:
            self.__age = age
        else:
            print("Возраст должен быть от 1 до 119")

# 2. Наследование
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "I am an animal"

class Dog(Animal):
    def speak(self):
        return "Woof"

class Cat(Animal):
    def speak(self):
        return "Meow"

# 3. Полиморфизм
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

# 4. Абстракция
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

# Примеры
if __name__ == "__main__":

     p = Person("Айжан", 20)
    print(p.name, p.get_age())
    p.set_age(25)
    print(p.get_age())
    p.set_age(-5)
    print(p.get_age())

    # Наследование
    dog = Dog("Buddy")
    cat = Cat("Kitty")
    print(dog.name, dog.speak())
    print(cat.name, cat.speak())

    # Полиморфизм
    car = Car()
    bike = Bicycle()
    print(move(car))
    print(move(bike))

    # Абстракция
    rect = Rectangle(10, 5)
    circle = Circle(7)
    print(rect.area())
    print(circle.area())
