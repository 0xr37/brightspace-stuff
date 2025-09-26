# CMPU 2016 Object-Oriented Programming
# TU857-2
# 2024-25, Semester 1: Python with Sunder Ali Khowaja
# SunderAli.Khowaja@tudublin.ie
#
# Tutorial 6: Association
# Date: 04-11-24


# Part 1: Python in-depth
# List Comprehensions

# List comprehensions in Python are a concise and powerful way to create
# lists. They allow you to build lists with a simple and readable syntax.

# Example 1: Creating a simple list
numbers = [number for number in range(1, 11)]
print(numbers)

# Example 2: filtering data
even_numbers = [num for num in numbers if num % 2 == 0]
print(even_numbers)

# Example 3: Applying Expressions
squares = [x**2 for x in range(1, 6)]
print(squares)


# Part 2: Composition and Aggregation

# For simplicity, these examples will not use encapsulation and just focus
# on the different forms of association.

# Example 1: Author and Book
# Basic Association. An author can write many books.
# An Aggregation.
class Author:
    def __init__(self, name):
        self.name = name

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author_obj = author

# Creating instances
js = Author("John Smith")
basic_python = Book("Python Basics", js)
advanced_python = Book("Advanced Python", js)
print(basic_python.author_obj.name)

# Example 2: The same as a composition
class Author:
    def __init__(self, name):
        self.name = name

class Book:
    def __init__(self, title, author_name):
        self.title = title
        self.author_obj = Author(author_name)

basic_python = Book("Python Basics", "John Smith")
advanced_python = Book("Advanced Python", "John Smith")
print(basic_python.author_obj.name)
# If all books by John Smith were deleted, John Smith wouldn't exist as an
# author anymore in our system either

# Example 3: Staggered Compositions
class Tire:
    def __init__(self, brand):
        self.brand = brand

class Wheel:
    def __init__(self, position):
        self.position = position
        self.tire = Tire("All-Season")

class Car:
    def __init__(self, make):
        self.make = make
        self.wheels = [Wheel("Front-Left"), Wheel("Front-Right"),
                       Wheel("Rear-Left"),  Wheel("Rear-Right")]

# Creating instances
toyota = Car("Toyota")

for wheel in toyota.wheels:
    print(f"{wheel.position}: {wheel.tire.brand}")


# Example 4:
# Composition: a class known as composite contains an object of another
# class known to as component. In other words, a composite class has a
# component of another class. Part-of relationship

class Room:
    def __init__(self, name, area):
        self.name = name
        self.area = area

class House:
    def __init__(self, address):
        self.address = address
        self.rooms = [Room("Living Room", 200), Room("Kitchen", 150),
                      Room("Bedroom", 180), Room("Bathroom", 50)]

    def get_total_area(self):
        return sum(room.area for room in self.rooms)

# Creating a house with four rooms
my_house = House("123 Main St.")

# Calculate the total area of the house
total_area = my_house.get_total_area()

# Output the details
print(f"My house at {my_house.address} has a total area of {total_area} square feet.")

# The composition relation between two classes is considered loosely
# coupled. That means that changes to the component class rarely affect the
# composite class, and changes to the composite class never affect the
# component class.

# Example 5: From the lecture slides:
# Composition and Aggregation with
# Employee and Salary example
class Salary:
    def __init__(self, pay):
        self.pay = pay

    def annual_salary(self):
        return (self.pay * 12)

# composition:

class Employee:
    def __init__(self, name, age, pay, bonus):
        self.name = name
        self.age = age
        self.bonus = bonus
        self.salary_object = Salary(pay) # here is the salary
        # object!!!

    def total_salary(self):
        return self.salary_object.annual_salary() + self.bonus
#
#
anna = Employee("Anna", 25, 2500, 10000)
print(f"Anna's total salary is: {anna.total_salary()} eur.")

del anna

print(anna.total_salary()) # causes an error. No more access to the Salary.
#
#
# aggregation:
#
class Employee:
    def __init__(self, name, age, bonus, salary):
        self.name = name
        self.age = age
        self.bonus = bonus
        self.salary_object = salary

    def total_salary(self):
        return self.salary_object.annual_salary() + self.bonus


sal = Salary(2500)
anna = Employee("Anna", 25, 10000, sal) # here is the salary object!
print(f"Anna's total salary is: {anna.total_salary()} eur.")

del anna

print(sal.annual_salary())


