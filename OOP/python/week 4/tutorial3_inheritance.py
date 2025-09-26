# CMPU 2016 Object-Oriented Programming
# TU857-2
# 2024-25, Semester 1: Python with Sunder Ali Khowaja
# SunderAli.Khowaja@tudublin.ie
#
# Tutorial 3: Inheritance.
#
# HOW TO USE THIS FILE:
# - Study each example
# - Copy sections of code into a separate file to try them out
# - This file should NOT be executed as one


# Example 0: Python in-depth look at: TYPE CASTING
# Python offers several built-in functions to perform type casting. The common ones include:
# int(): To convert a value to an integer.
# float(): To convert a value to a floating-point number.
# str(): To convert a value to a string.
# bool(): To convert a value to a Boolean (True or False).
# list(): To convert other data types (e.g., a tuple) to a list.
# tuple(): To convert other data types (e.g., a list) to a tuple.

# Casting to integer
num_str = "42" # This is a string type

if isinstance(num_str, str):
    print("num_str is a string")
elif isinstance(num_str, int):
    print("num_str is an integer.")
else:
    print("num_str is something else.")

num_int = int(num_str)

if isinstance(num_int, str):
    print("num_int is a string")
elif isinstance(num_int, int):
    print("num_int is an integer.")
else:
    print("num_int is something else.")


# input() always returns a STRING
user_input = input("Enter a number: ")
if isinstance(user_input, str):
    print("user_input is a string")
elif isinstance(user_input, int):
    print("user_input is an integer.")
else:
    print("user_input is something else.")

# In order to make it be something else, you need to type cast it into
# something new:
corrected_input = int(user_input)
if isinstance(corrected_input, str):
    print("corrected_input is a string")
elif isinstance(corrected_input, int):
    print("corrected_input is an integer.")
else:
    print("corrected_input is something else.")

# Example 1: Basic Inheritance
# Let's begin with a simple example involving two classes: Person and
# Student. A Student is a specific type of Person.
# In this basic example, the Student class inherits the introduce method
# from the Person class. We create instances of both classes, and they can
# use the introduce method to introduce themselves.

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hi, I'm {self.name}, and I am {self.age} years old.")

class Student(Person):
    pass

# Creating a student instance. Note how this does not need a Person object.
student1 = Student("Bob", 20)
#
# # The student does not implement the introduce() method. The Python
# # interpreter goes looking in the parent class for the definition of the
# # method.
student1.introduce()


# Example 2: you could create a simple person if you want to:
person1 = Person("Alice", 30)

# Using the introduce method
# Both instances use the same introduce method
person1.introduce()

# Example 3: Now, let's add some additional attributes specific to students.

class Student(Person):
    # Here, we've extended the Student class to include a student_id
    # attribute and an info method. We call the constructor of the
    # parent class using super() to set the name and age attributes
    # inherited from the Person class.

    def __init__(self, name, age, student_id):
        super().__init__(name, age)  # Call the parent class's init
        # When you try out this example in your own self-study time,
        # try commenting out the line with super() and see what happens.

        # Add an attribute unique to the Student class
        self.student_id = student_id

    def info(self):
        print(f"I am a student with ID {self.student_id}.")

# Creating instances
student2 = Student("Charlie", 22, "S12345")

# Using the introduce and info methods
student2.introduce()
student2.info()

# Example 4: Method Overriding
class Student(Person):
    def __init__(self, name, age, student_id): # no change
        super().__init__(name, age)
        self.student_id = student_id

    def info(self):
        print(f"I am a student with ID {self.student_id}.")

    def introduce(self):  # Overriding the introduce method
        print(f"Hello, I'm {self.name}, a student with ID {self.student_id}.")

# Creating instances
student3 = Student("David", 25, "S67890")

# Using the overridden introduce method
student3.introduce()

# In this example, we've overridden the introduce method in the Student
# class to provide a different introduction. When you call
# student3.introduce(), the overridden method in the Student class is
# executed.

# Example 5: Access modifiers
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self._protected_info = "This is a protected attribute"
        self.__private_info = "This is a private attribute"

    # Using decorators for accessing protected and private attributes
    @property
    def protected_info(self):
        return self._protected_info

    @property
    def private_info(self):
        return self.__private_info

    @private_info.setter
    def private_info(self, value):
        self.__private_info = value

class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id



# Creating instances
student4 = Student("Eva", 21, "S24680")

# Demonstrating access to public variables:
print(f"My name is {student4.name} and I am {student4.age} years old.")

# Accessing protected and private attributes
print(student4.protected_info)  # Using the getter
student4.private_info = "This is a modified private attribute"  # Using the setter
print(student4.private_info) # Using the getter

# Attempt to access the real private attribute
# print(student4.__private_info)  # This will result in an AttributeError

# However, protected is just a naming convention in Python and not enforced.
# You can do the following but are discouraged from doing so. If you do
# this, you demonstrate that you haven't understood the concept. In Java you
# won't be allowed to do the following:
# print(student4._protected_info)






