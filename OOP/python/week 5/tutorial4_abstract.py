# CMPU 2016 Object-Oriented Programming
# TU857-2
# 2024-25, Semester 1: Python with Sunder Ali Khowaja
# SunderAli.Khowaja@tudublin.ie
#
# Tutorial 4: Abstract Classes.
#             Python in-depth: __str__
#
# HOW TO USE THIS FILE:
# - Study each example
# - Copy sections of code into a separate file to try them out
# - This file should NOT be executed as one

# Example 1: Python in-depth class variable vs instance variable This
# example was inspired by student's way of creating variables just anywhere
# in the code. In this example, we have a Student class with a class
# variable total_students that keeps track of the total number of students.
# Each student object has instance variables, name and age, which store the
# student's name and age.
#
# When you create instances of the Student class, the total_students class
# variable is incremented by 1 for each new student. The display_info method
# is used to display the information of each student along with the total
# number of students, demonstrating both instance and class variables.
#
# By accessing the class variable total_students both through an instance
# and directly as a class variable, you can observe the difference between
# class variables (shared by all instances) and instance variables (unique
# to each instance).
class Student:
    # Class variable to store the total number of students
    # The Python code guide notation for class variables is to spell the
    # variable in all caps.
    TOTAL_STUDENTS = 0

    def __init__(self, name, age):
        self.name = name  # Instance variable to store the student's name
        self.age = age    # Instance variable to store the student's age

        # Increment the total_students class variable when a new student is created
        Student.TOTAL_STUDENTS += 1

    def display_info(self):
        # Access both instance variables and the class variable in this method
        print(f"Name: {self.name}, Age: {self.age}, Total Students: "
              f"{Student.TOTAL_STUDENTS}")

# Create instances of Student
student1 = Student("Alice", 20)
student1.display_info()

student2 = Student("Bob", 22)
student2.display_info()

student3 = Student("Ali",30)
student3.display_info()
# # create more students and see how the count goes up
#
# # Access the class variable directly
print(f"Total students (accessed as a class variable): {Student.TOTAL_STUDENTS}")

# This variable can also be accessed by the instance.
# It is not customary to do this. This serves only for demonstration
# purposes.
# print(f"Total students (accessed as a class variable): {student3.TOTAL_STUDENTS}")

# Example 2:
# This example demonstrates how class variables and instance
# variables are used to store different types of data in an organized manner.
class SchoolCourse:
    SCHOOL_NAME = "XYZ School"  # Class variable to store the school name

    def __init__(self, course_name, teacher):
        self.course_name = course_name  # Instance variable to store the course name
        self.teacher = teacher  # Instance variable to store the teacher's name
        self.students = []  # Instance variable to store a list of students in the course

    def enroll_student(self, student_name):
        self.students.append(student_name)

    def list_students(self):
        return self.students


# Creating instances of SchoolCourse
math_course = SchoolCourse("Mathematics", "Mr. Johnson")
history_course = SchoolCourse("History", "Mrs. Davis")

# Enrolling students
math_course.enroll_student("Alice")
math_course.enroll_student("Bob")
history_course.enroll_student("Sarah")
history_course.enroll_student("David")

# Displaying class-level and instance-level information
print(f"School: {SchoolCourse.SCHOOL_NAME}")
print(f"{math_course.course_name} Course Teacher: {math_course.teacher}")
print(f"{history_course.course_name} Course Teacher: {history_course.teacher}")

print(f"{math_course.course_name} Students: {math_course.list_students()}")
print(
    f"{history_course.course_name} Students: {history_course.list_students()}")


# Example 3:
# Python in-depth overloading __str__
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Name: {self.name}, Age: {self.age}"

person = Person("Alice", 30)
print(person)  # Calls the custom __str__ method

# Example 4:
# Abstract Classes In this example, the abstract class Flower
# defines a common attribute color and an abstract method bloom(). The
# concrete subclasses Rose and Lily inherit from Flower and provide their
# own implementations for the bloom() method. Attempting to create an
# instance of the abstract class Flower will result in a TypeError.
from abc import ABC, abstractmethod

class Flower(ABC):
    def __init__(self, color):
        self.color = color

    @abstractmethod
    def bloom(self):
        pass

class Rose(Flower):
    def bloom(self):
        return f"A {self.color} rose blooms with fragrance."

class Lily(Flower):
    # pass
    def bloom(self):
        return f"A {self.color} lily blooms gracefully."

# Uncommenting the following line will result in a TypeError since Flower is an abstract class.
flower = Flower("red")

red_rose = Rose("red")
white_lily = Lily("white")

print(red_rose.bloom())  # Output: A red rose blooms with fragrance.
print(white_lily.bloom())  # Output: A white lily blooms gracefully.

# some_flower = Flower("pink") # TypeError here

# Example 5:
# In this example, we have an abstract class Vehicle with an
# abstract method start_engine(). Three concrete subclasses, Car,
# Motorcycle, and Bus, inherit from Vehicle. Each subclass provides its own
# implementation of the start_engine() method.
#
# We create instances of these vehicles and store them in a list
# my_vehicles. Then, using polymorphism, we iterate through the list and
# call the start_engine() method for each vehicle, which results in the
# appropriate message for each type of vehicle.
from abc import ABC, abstractmethod

class Vehicle(ABC):
    def __init__(self, make, model):
        self.make = make
        self.model = model

    @abstractmethod
    def start_engine(self):
        pass

class Car(Vehicle):
    def start_engine(self):
        return f"The {self.make} {self.model} car's engine is running."

class Motorcycle(Vehicle):
    def start_engine(self):
        return f"The {self.make} {self.model} motorcycle's engine is revving."

class Bus(Vehicle):
    def start_engine(self):
        return f"The {self.make} {self.model} bus's engine is idling."

# Create instances of different vehicles
my_car = Car("Toyota", "Yaris")
my_motorcycle = Motorcycle("Harley-Davidson", "Sportster")
my_bus = Bus("Volvo", "XCelsior")

# Store the vehicles in a list
my_vehicles = [my_car, my_motorcycle, my_bus]

# Start the engines for all vehicles in the list
for vehicle in my_vehicles:
    print(vehicle.start_engine())



