# -*- coding: utf-8 -*-
"""
Created on Sun Oct 13 13:52:10 2024

@author: Asus
"""

#Polymorphism is derived from Greek, which means many form

from abc import ABC, abstractmethod

class Shape:
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
        
    def area(self):
        return 3.14 * self.radius ** 2

class Square(Shape):
    def __init__(self, side):
        self.side = side
        
    def area(self):
        return self.side ** 2

class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height
    
    def area(self):
        return self.base * self.height * 0.5


shapes = [Circle(4), Square(5), Triangle(6,7)]

for shape in shapes:
    print(f"{shape.area()}cm²") #In windows its alt + 0178


class Pizza(Circle):
    def __init__(self, topping, radius):
        super().__init__(radius)
        self.topping = topping
    

shapes = [Circle(4), Square(5), Triangle(6,7), Pizza("Pepperoni", 15)]

for shape in shapes:
    print(f"{shape.area()}cm²") #In windows its alt + 0178
