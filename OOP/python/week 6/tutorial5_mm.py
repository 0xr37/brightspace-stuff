# CMPU 2016 Object-Oriented Programming
# TU857-2
# 2024-25, Semester 1: Python with Sunder Ali Khowaja
# SunderAli.Khowaja@tudublin.ie
#
# Tutorial 5: Magic Methods and operator overloading
# Date: 21-10-24


# Python Examples:

# # Simple example to illustrate the use of count()
# We then move to the Python documentation to discuss how to
# use the official documentation and how to find out which version
# you use.
fruits = ["apple", "banana", "orange", "apple", "kiwi", "apple"]
count_of_apples = fruits.count("apple")
print(count_of_apples)  # Output: 3

# use of isinstance() vs type():
class Dog:
    def __init__(self, name):
        self.name = name

class Cat:
    def __init__(self, name):
        self.name = name

# Create instances
dog = Dog("Buddy")
cat = Cat("Whiskers")

# Check if the objects are instances of a specific class
is_dog = isinstance(dog, Dog)
is_cat = isinstance(cat, Cat)

print(is_dog)  # Output: True (dog is an instance of the Dog class)
print(is_cat)  # Output: True (cat is an instance of the Cat class)
print(type(dog)) # Output: <class '__main__.Dog'>

# Python Object example. Those magic attributes
# self.__class__.__name__

class Vehicle:
    def __init__(self, make, model):
        self.make = make
        self.model = model

    def display_info(self):
        print(f"This vehicle is a {self.__class__.__name__}: {self.model} "
              f"{self.make}")

    def display_family_tree(self):
        print(f"This class called {self.__class__.__name__} has a parent "
              f"class called {self.__class__.__bases__}.")

class Car(Vehicle):
    pass

class Truck(Vehicle):
    pass

# Create instances
car = Car("Toyota", "Yaris")
truck = Truck("Ford", "F-150")

# Display information about the vehicles
car.display_info()  # Output: This vehicle is a Car: Toyota Camry
truck.display_info()  # Output: This vehicle is a Truck: Ford F-150

truck.display_family_tree() # Output: This class called Truck has a parent
# class called (<class '__main__.Vehicle'>,).

# Python Basic: mutable and immutable data types
int_example = 1
print(id(int_example))
int_example += 1
print(int_example)
print(id(int_example))

hello_str = "hello"
print(id(hello_str))
hello_str += " world"
print(hello_str)
print(id(hello_str))

fruits = ["apples", "bananas"]
print(id(fruits))
fruits.append("kiwi")
print(fruits)
print(id(fruits))

# Magic Methods: __str__
# The Book class represents a book object with attributes
# for title, author, and publication year. The __str__ method is used to
# provide a custom string representation for book objects, making it more
# suitable for a "real-world" scenario. When you print a Book instance,
# it will display the book's details in a human-readable format.
class Book:
    def __init__(self, title, author, publication_year):
        self.title = title
        self.author = author
        self.publication_year = publication_year

    def __str__(self):
        return f"{self.title} by {self.author}, published in {self.publication_year}"

book = Book("To Kill a Mockingbird", "Harper Lee", 1960)
print(book)

# A second example:
# The __str__ method defines a custom string representation for
# the Point class. You can also use the str() function to explicitly convert
# an object to its string representation.
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"Point({self.x}, {self.y})"

p = Point(3, 4)
print(str(p))  # Explicitly using the str() function

# Magic method __repr__ and the difference between __repr__ and __str__
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Point has two variables: x:{self.x}, and y:{self.y}"

point = Point(3, 4)
print(repr(point))

# Now with both:
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"Point({self.x}, {self.y})"

    def __repr__(self):
        return f"Point has two variables: x:{self.x}, and y:{self.y}"


point = Point(3, 4)
print(repr(point)) # explicitly calling __repr__
print(str(point))

# Another example of __repr__
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __repr__(self):
        return f"Student(name='{self.name}', age={self.age})"

students = [Student("Alice", 20), Student("Bob", 22)]
print(students)

# + operator overlaoding
# The Point class defines a custom
# __add__ method to add Point objects based on their x and y coordinates.

# we are used to being able to do things like:
print(3+5) # the interpreter knows that these are ints and does an addition
print("hello" + " world") # the interpreter knows that these are strings and
# adjusts the behaviour to do string concatenation
# What happens for your own custom classes?

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        result_x = self.x + other.x
        result_y = self.y + other.y
        return f"Point({result_x}, {result_y})"

point1 = Point(3, 4)
point2 = Point(5, 5)

print(point1 + point2)

# Another example. Here overloading the == operator.
# The Person class defines a custom __eq__ method to compare
# Person objects based on their name and age. We add Person objects to a
# list and then use the count method to count how many times the custom
# equality comparison finds an object equal to alice.
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __eq__(self, other):
        if isinstance(other, Person):
            return self.name == other.name and self.age == other.age
        return False

people = [Person("Alice", 25), Person("Bob", 30), Person("Alice", 25)]
print(people.count(Person("Alice", 25)))  # 2, custom equality check
#

# Another example, here overloading the < operator using  __lt__
# we define a Student class with a __lt__ method that
# compares the age attribute of two Student instances.
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __lt__(self, other):
        return self.age < other.age

# Create instances
student1 = Student("Alice", 25)
student2 = Student("Bob", 30)

# Use the less-than operator to compare instances
result = student1 < student2

# Print the result
print(f"Is Alice younger than Bob? "
      f"{result}")  # Output: True


