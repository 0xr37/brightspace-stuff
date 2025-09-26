# CMPU 2016 Object-Oriented Programming
# TU857-2
# 2024-25, Semester 1: Python with Sunder Ali Khowaja
# SunderAli.Khowaja@tudublin.ie
#
# Tutorial 1: Introduction to Objects, Classes, Attributes and Methods.
# An object is just an idea of a unit that
# defines states and behaviours.
#
# HOW TO USE THIS FILE:
# - Study each example
# - Copy sections of code into a separate file to try them out
# - This file should NOT be executed as one
# 
# Example 1:
# a simple object that does nothing just
# to learn about the syntax:
class Student:
    pass

# usage
Ali = Student()

# Example 2:
# a student that does something
class Student:
    def enroll_to_module(self):
        print("Student enrolled to a module")


# usage
Ali = Student()
Ali.enroll_to_module()


# Example 3:
# a class  that initialises values

class Student:
    def __init__(self, name):
        self.name = name

    # notice how every method in the class has
    # access to the name variable because it is
    # added to self
    def enroll_to_module(self):
        print(f"{self.name} enrolled in a module")


# usage
Ali = Student("Ali")
Ali.enroll_to_module()
#

# Example 4:
#
# class that demonstrates local variables and
# instance variables (those that are attached to self)
class Student:
    def __init__(self, name):
        self.name = name

    # notice how every method in the class has
    # access to the name variable because it is
    # added to self
    def enroll_to_module(self):
        module = "Object Oriented Programming"
        print(f"{self.name} enrolled to a module called {module}")


    def print_modules(self):
        # the following does not work as module is unknown
        # module was just a local variable used in a
        # different method
        print(f"Module: {module}")  # this line causes the error

        # the instance variable is known:
        print(f"my name is {self.name}")


# usage
Ali = Student("Ali")
Ali.enroll_to_module()

# the following causes an error
# bianca.print_modules()

# Example 5:
# another example on scope

x = 10  # Global variable

class MyClass:
    x = 5  # Class-level attribute

    def print_values(self, y):
        z = 3  # Local variable
        print(x)  # Access global variable
        print(self.x)  # Access class-level attribute
        print(y)  # Access method parameter
        print(z)  # Access local variable


mc = MyClass()
mc.print_values(2)
