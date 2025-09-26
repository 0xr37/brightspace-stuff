# -*- coding: utf-8 -*-
"""
Created on Sun Oct 13 14:10:46 2024

@author: Asus
"""

#Operator Overloading + Polymorphism

a = 5
b = 'World'

print(a + b)

#Synthetic Sugar

a = 5
b = 6

print( a + b )

print(int.__add__(a,b))

class Student:
    
    def __init__(self, m1, m2):
        self.m1 = m1
        self.m2 = m2


s1 = Student(58,59)
s2 = Student(60,65)

s3 = s1 + s2

class Student1:
    
    def __init__(self, m1, m2):
        self.m1 = m1
        self.m2 = m2
    
    def __add__(self, other):
        m1 = self.m1 + other.m1
        m2 = self.m2 + other.m2
        s3 = Student1(m1,m2)
        
        return s3

s1 = Student1(58,59)
s2 = Student1(60,65)

s3 = s1 + s2

print(s3.m2)


class Student2:
    
    def __init__(self, m1, m2):
        self.m1 = m1
        self.m2 = m2
    
    def __add__(self, other):
        m1 = self.m1 + other.m1
        m2 = self.m2 + other.m2
        s3 = Student2(m1,m2)
        
        return s3
    
    def __gt__(self, other):
        r1 = self.m1 + self.m2
        r2 = other.m1 + other.m2
        if r1 > r2:
            return True
        else:
            return False

s1 = Student2(58,69)
s2 = Student2(60,65)

s3 = s1 + s2

if s1 > s2:
    print("s1 wins")
else:
    print("s2 wins")

