# CMPU 2016 Object-Oriented Programming
# TU857-2
# 2024-25, Semester 1: Python with Sunder Ali Khowaja
# SunderAli.Khowaja@tudublin.ie
#
# Tutorial 9: Testing
# Date: 25-11-24

# Part 2: testing. This is the test framework file.

#test_calculator.py

import unittest
from calculator import Calculator

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.cal = Calculator()
        print("Setting up a test...")

    def tearDown(self):
        print("Tearing down the test...")
        del self.cal

    @unittest.expectedFailure
    def test_add(self):
        print("in add test")
        result = self.cal.add(3, 5)
        self.assertEqual(result, 7)

    def test_divide(self):
        print("in divide test")

        # testing values
        result = self.cal.divide(10,5)
        self.assertEqual(result, 5)

        # test for exceptions
        with self.assertRaises(ValueError):
            self.cal.divide(5,0)


if __name__ == '__main__':
    unittest.main()

