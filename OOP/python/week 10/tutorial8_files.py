# CMPU 2016 Object-Oriented Programming
# TU857-2
# 2024-25, Semester 1: Python with Sunder Ali Khowaja
# SunderAli.Khowaja@tudublin.ie
#
# Tutorial 8: File Handling
# Date: 18-11-2024


# Part 1.1: Python in-depth topic: for...else

# The for...else structure in Python provides a way to execute a block of
# code if the for loop completes normally (without encountering a break
# statement).


# for variable in iterable:
#     # Code to execute in the loop
#     if condition:
#         # Code to execute when the condition is met
#         break
# else:
#     # Code to execute after the loop, if it completes without a break


# Suppose we want to check if a list contains an even number. If found,
# we'll print a message, and if not, we'll print another message.
# numbers = [1, 3, 5, 7, 8, 9]
#
# for num in numbers:
#     if num % 2 == 0:
#         print(f"Found an even number: {num}")
#         break
# else:
#     print("No even numbers found in the list.")


# Part 1.2: Python in-depth topic: other containers: dictionary

# Creating an empty dictionary
empty_dict = {}

# Creating a dictionary with key-value pairs
person = {'name': 'John', 'age': 30, 'city': 'New York'}

# Accessing values using keys
print(person['name'])  # Output: John
print(person['age'])  # Output: 30

# Modifying values
person['age'] = 31
print(person)  # Output: {'name': 'John', 'age': 31, 'city': 'New York'}

# Adding a new key-value pair
person['occupation'] = 'Engineer'
print(person)  # Output: {'name': 'John', 'age': 31, 'city': 'New York',
# 'occupation': 'Engineer'}

# Removing a key-value pair
del person['city']
print(person)  # Output: {'name': 'John', 'age': 31, 'occupation': 'Engineer'}

# Dictionary methods
keys = person.keys()  # Get a list of keys
values = person.values()  # Get a list of values
items = person.items()  # Get a list of key-value pairs

print(keys)  # Output: dict_keys(['name', 'age', 'occupation'])
print(values)  # Output: dict_values(['John', 31, 'Engineer'])
print(
    items)  # Output: dict_items([('name', 'John'), ('age', 31), ('occupation', 'Engineer')])

# Check if a key exists
print('name' in person)  # Output: True
print('hobby' in person)  # Output: False

# Iterating through keys
for key in person:
    print(key, person[key])

# Iterating through key-value pairs
for key, value in person.items():
    print(key, value)

# Part 1.3: Python in-depth topic: the with statement

# The with statement is used to simplify the management of resources that
# need to be acquired and released.

# Custom context manager
# class CustomContext:
#     def __enter__(self):
#         print("Entering the custom context")
#         return self
#
#     def __exit__(self, exc_type, exc_value, traceback):
#         print("Exiting the custom context")
#
# with CustomContext() as cc:
#     print("Inside the custom context")


# import requests
#
# class WebsiteReader:
#     def __enter__(self):
#         print("Entering the website reader context")
#         return self
#
#     def __exit__(self, exc_type, exc_value, traceback):
#         print("Exiting the website reader context")
#
#     def read_website(self, url):
#         response = requests.get(url)
#         if response.status_code == 200:
#             return response.text
#         else:
#             raise ConnectionError(f"Failed to fetch content. Status code: "
#                                   f"{response.status_code}")
#
# # Example of using the 'with' statement to read content from a website
# url_to_read = 'https://www.example.com'
# with WebsiteReader() as web_reader:
#     try:
#         content = web_reader.read_website(url_to_read)
#         print(f"Content from {url_to_read}:\n{content}")
#     except ConnectionError as e:
#         print(f"Error: {e}")

# Outputs:
# Entering the website reader context
# Content from https://www.example.com:
# <!doctype html>
# ...
# Exiting the website reader context


# Part 2: File Handling in Python

# 1: Opening a file
# Opening a file for reading
# file = open("example.txt", "r")

# reading from a file
# Reading the entire content
# content = file.read()
# print(content)

# Reading one line at a time
# line = file.readline()
# print(line)

# Reading all lines into a list
# lines = file.readlines() # notice that the return type here is a list of
# strings where every line in the file is a string in the list.
# print(lines)
#
# file.close()

# 2: Writing to a file:
# Opening a file for writing
# Try this twice: once with an existing file and once with a file that does
# not exist.
# file = open("example2.txt", "w")
#
# # Writing content to the file
# file.write("Hello, this is a sample text.")
#
# file.close()

# 3. Appending to a File.
# Opening a file for appending
# file = open("example.txt", "a")
#
# # Appending content to the file
# file.write("\nAppending more text.")
#
# file.close()

# 4. Using the with statement
# Using with statement
# with open("example.txt", "r") as file:
#     content = file.read()
#     print(content)

# 5. Exception Handling
# try:
#     with open("example.txt", "r") as file: # change the name of the file
#         # between
#         # something that exists and something that doesn't exist.
#         content = file.read()
#         print(content)
# except FileNotFoundError:
#     print("File not found.")
# except Exception as e: # to force this, you could change the rights on the
#     # file so that it cannot be read. What error message do you get then?
#     # An error occurred: [Errno 13] Permission denied: 'example.txt'
#     print(f"An error occurred: {e}")

# bigger example: word cloud

import string


class WordCloud:

    def __init__(self, speech):
        self._dict = self.create_dict(speech)

    @property
    def dict(self):
        return self._dict

    def create_dict(self, speech):
        """Opens an input file from the argument speech.
        Reads the file line by line.
        Creates a dictionrary containg the word itself and how often if
        appears.
        Makes a call to add_to_dict.
        :return Dictionary of words with count if everything worked,
        otherwise returns None."""

        try:
            speech = open(speech, "r")
        except FileNotFoundError as fnfe:
            print(f"No such file: \n{fnfe}")
            return None
        except Exception as e:
            print(f"Unexpected error: \n {e}")
            return None
        else:
            # we define a few stop words
            english_stop_words = ["the", "a", "that", "we", "to", "here",
                                  "and", "our",
                                  "have", "of", "for",
                                  "it", "but", "what", "not", "in", "is", "us",
                                  "this", "are", "they", "shall", "cannot"]

            my_dict = {}  # create the container

            for line in speech:
                line = line.split()
                for word in line:
                    # make sure the word has no punctuation at the end
                    # make sure everything is lower case, so we count the
                    # same words regardless of capital or not.
                    word = word.lower().rstrip(string.punctuation)
                    if word in english_stop_words:
                        continue
                    else:
                        self.add_to_dict(word, my_dict)

            speech.close()

        return my_dict

    def add_to_dict(self, word, the_dict):
        """Called by create_dict and populates the existing dictionary.
        Takes a dictionary as an argument.
        :return upated Dictionary"""

        for key in the_dict.keys():
            if key == word:
                the_dict[key] = the_dict[key] + 1
                return the_dict
        else:
            the_dict[word] = 1
            return the_dict

    def create_html(self, the_dict, output_file):
        """Creates a html file. The name of the file is taken as an
        argument. The size of each word displayed in the html is calculated
        based on the first argument which is multiplied by 10 to get a
        decent size print size in the html."""
        try:
            html_file = open(output_file, "w")
        except PermissionError as pe:
            print(f"Permission denied: \n{pe}")
        except Exception as e:
            print(f"Unexpected error: \n {e}")
        else:
            html_file.write('<!DOCTYPE html>\
            <html>\
            <head lang="en">\
            <meta charset="UTF-8">\
            <title>Tag Cloud Generator</title>\
            </head>\
            <body>\
            <div style="text-align: center; vertical-align: middle; '
                            'font-family: arial; color: white; '
                            'background-color:black; border:1px solid black">')

            for key in the_dict.keys():
                html_file.write('<span style="font-size: ')
                html_file.write(str(the_dict[key] * 10))
                html_file.write('px"> ')
                html_file.write(key)
                html_file.write('</span>')

            html_file.write('</div>\
        </body>\
        </html>')

wc = WordCloud("malala.txt")

print(wc.dict)

if wc.dict:
    wc.create_html(wc.dict, "output.html")
else:
    print("Issue with input files.")
