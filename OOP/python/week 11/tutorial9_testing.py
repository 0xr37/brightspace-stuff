# CMPU 2016 Object-Oriented Programming
# TU857-2
# 2024-25, Semester 1: Python with Sunder Ali Khowaja
# SunderAli.Khowaja@tudublin.ie
#
# Tutorial 9: Testing
# Date: 25-11-24

# Part 1 Python in-depth: Decorators

# A decorator is a function that takes another function and extends its
# behavior. It is applied using the @decorator syntax.
def my_decorator(func):
    def wrapper():
        print("Something is happening before the function is called.")
        func()
        print("Something is happening after the function is called.")
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

# Calling the decorated function
say_hello()

# In this example, my_decorator is a simple decorator that wraps the
# say_hello function. It prints messages before and after calling the
# original function.

# Decorating functions with arguments
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Something is happening before the function is called.")
        func(*args, **kwargs)
        print("Something is happening after the function is called.")
    return wrapper

@my_decorator
def greet(name):
    print(f"Hello, {name}!")
#
# Calling the decorated function with arguments
greet("Alice")

# decorating class methods
def my_decorator(func):
    def wrapper(self, *args, **kwargs):
        print("Something is happening before the method is called.")
        func(self, *args, **kwargs)
        print("Something is happening after the method is called.")
    return wrapper

class MyClass:
    @my_decorator
    def my_method(self):
        print("Hello from MyClass!")

# # Creating an instance and calling the decorated method
obj = MyClass()
obj.my_method()

# Args and kwargs
# *args stands for "arguments" and allows you to pass a variable number of
# non-keyword (positional) arguments to a function. It collects these
# arguments into a tuple.

# **kwargs stands for "keyword arguments" and allows you to pass a variable
# number of keyword arguments to a function. It collects these arguments
# into a dictionary.

def example_function(*args):
    for arg in args:
        print(arg)

# Calling the function with different numbers of arguments
example_function(1, 2, 3)
example_function('a', 'b')
example_function('apple', 'banana', 'cherry')

# In this example, *args allows the function to accept any number of
# positional arguments. The arguments are collected into a tuple named args,
# which can be iterated over.

# Remember last week we talked about dictionaries, and keys and values.

def example_function(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

# Calling the function with different numbers of keyword arguments
example_function(name='Alice', age=30)
example_function(city='New York', country='USA')

# Here, **kwargs allows the function to accept any number of keyword
# arguments. The arguments are collected into a dictionary named kwargs,
# which can be iterated over.

# using both together:
def example_function(arg1, *args, kwarg1='default', **kwargs):
    print(f"arg1: {arg1}")
    print(f"args: {args}")
    print(f"kwarg1: {kwarg1}")
    print(f"kwargs: {kwargs}")

# Calling the function with a mix of arguments
example_function('first', 2, 3, kwarg1='custom', name='Bob', age=25)

# In this case, the function has a mix of regular arguments (arg1), *args,
# default keyword arguments (kwarg1), and **kwargs. This allows the function
# to be flexible in handling various types of inputs.
#
# Using *args and **kwargs makes your functions more versatile and adaptable
# to different use cases. They are particularly useful when defining
# functions that need to handle an unknown or variable number of arguments.

# Part 2: Testing
# see file_utility.py