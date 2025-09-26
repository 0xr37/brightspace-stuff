# -*- coding: utf-8 -*-
"""
Created on Sun Oct 13 13:45:07 2024

@author: Asus
"""

class Duck:
    
    def walk(self):
        print("This duck is walking")
    
    def talk(self):
        print("This duck is qwuacking")

class Chicken:
    
    def walk(self):
        print("This chicken is walking")
        
    def talk(self):
        print("This chicken is clucking")

class Person():
    
    def catch(self, duck):
        duck.walk()
        duck.talk()
        
        print("You caught the critter!")

duck = Duck()
chicken = Chicken()
person = Person()

person.catch(chicken)

#If walk like a duck, its quack likes a duck, then it must be a duck

#If you remove the walk method from a chicken then it will not work. 

"""
Concept: where the class of an object is less important than the method/attributes
class type is not checked if minimum methods/attributes are present.
"""