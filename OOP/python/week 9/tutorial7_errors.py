# CMPU 2016 Object-Oriented Programming
# TU857-2
# 2023-24, Semester 1: Python with Sunder Ali Khowaja
# SunderAli.Khowaja@tudublin.ie
#
# Tutorial 7: Error Handling in Python
# Date: 11-11-24

# Today we're not doing a Python in-depth section, as we have a lot to cover
# on exception handling.

# 1. Basic try-except
class SimpleClass:
    def divide(self, x, y):
        try:
            result = x / y
        except ZeroDivisionError:
            # for illustration purposes we write these messages to screen.
            # Typically, you wouldn't do that. You'd hide from a user that
            # any errors have occurred and set any variables that are used
            # later in the program to appropriate values.
            print("Cannot divide by zero!")

            result = 0

        print(result)


# Example usage
simple_instance = SimpleClass()
simple_instance.divide(10, 2)  # Output: Result: 5.0
simple_instance.divide(8, 0)   # Output: Cannot divide by zero!


# 2. Handling multiple exceptions
class MultipleExceptionsClass:
    def safe_divide(self, x, y):
        try:
            result = x / y
        except ZeroDivisionError as e:
            print(f"Error:\n {e}")
            result = 0
        except TypeError as te:
            print(f"Error:\n {te}")
            result = 0
        except Exception as e:
            # It is good practice to always include a general exception. We
            # just cannot think of everything at the beginning that could
            # possibly go wrong in our code.
            print(f"Unexpected error: \n {e}")
            result = 0

        print(result)


# Example usage
multiple_instance = MultipleExceptionsClass()
multiple_instance.safe_divide(10, 2)  # Output: Result: 5.0
multiple_instance.safe_divide(8, '2')  # Output: Error: unsupported operand
# type(s) for /: 'int' and 'str'


# 3.: Including else and finally
class ElseFinallyClass:
    def complex_operation(self, data):
        try:
            result = data['value'] * 2
        except KeyError:
            print("Key 'value' not found!")
        except Exception as e:
            print("Unexpected error: \n {e}")
        else: # This will be executed if no errors at all occurred
            print("Result:", result)
        finally: # This will be executed either way, often used for clean-up
            # operations
            print("Operation completed.")

# Example usage
else_finally_instance = ElseFinallyClass()
else_finally_instance.complex_operation({'value': 5})  # Output: Result: 10
# \n Operation completed.
else_finally_instance.complex_operation({'number': 8})  # Output: Key
# 'value'  not found! \n Operation completed.

# 4.: Custom Exceptions
# class NegativeValueError(Exception):
#     def __init__(self, value):
#         super().__init__(f"Error: Negative value ({value}) is not allowed.")

# alternative creation of a Custom Exception:
class NegativeValueError(Exception):
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return f"Custom error: Negative value ({self.value}) is not allowed."


class ValueChecker:
    def check_value(self, value):
        # try:
        if value < 0:
            raise NegativeValueError(value)
        else:
            print(f"Value ({value}) is valid.")
        # except NegativeValueError as nve:
        #     print(nve)
        # except Exception as e:
        #     print(f"Unexpected error: \n {e}")

# Example usage
value_checker_instance = ValueChecker()

try:
    value_checker_instance.check_value(5)   # Output: Value is valid.
except NegativeValueError as nve:
    print(nve)
except Exception as e:
    print(f"Unexpected error: \n {e}")
else:
    print("No errors")


try:
    value_checker_instance.check_value(-2)   # Output: Error: Negative value
except NegativeValueError as nve:
    print(nve)
except Exception as e:
    print(f"Unexpected error: \n {e}")
else:
    print("No errors")
# (-2) is not allowed.










