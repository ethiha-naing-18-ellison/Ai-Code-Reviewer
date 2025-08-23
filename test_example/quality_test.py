#!/usr/bin/env python3
"""
Code Quality Test File - Contains various code quality issues
"""

import os
import sys

# Quality Issue 1: Unused variable
unused_var = 42

# Quality Issue 2: Unused import
import math

# Quality Issue 3: Magic number
def calculate_area(radius):
    return 3.14159 * radius * radius

# Quality Issue 4: Long function with many parameters
def long_function_with_many_parameters(param1, param2, param3, param4, param5, param6, param7, param8, param9, param10):
    # This function is too long and has too many parameters
    result = 0
    for i in range(1000):
        result += i * param1 + param2 - param3 * param4 / param5 + param6 - param7 + param8 + param9 + param10
    return result

# Quality Issue 5: Duplicate code
def duplicate_function1():
    print("Hello")
    print("World")
    return "Hello World"

def duplicate_function2():
    print("Hello")
    print("World")
    return "Hello World"

# Quality Issue 6: Complex nested conditions
def complex_conditions(a, b, c, d, e):
    if a > 0:
        if b > 0:
            if c > 0:
                if d > 0:
                    if e > 0:
                        return True
    return False

# Quality Issue 7: Poor variable naming
def bad_naming():
    x = 10
    y = 20
    z = x + y
    return z

# Quality Issue 8: Missing error handling
def risky_function():
    file = open("nonexistent.txt", "r")
    content = file.read()
    file.close()
    return content

if __name__ == "__main__":
    # Test all quality issues
    print("Testing code quality issues...")
    calculate_area(5)
    long_function_with_many_parameters(1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
    duplicate_function1()
    duplicate_function2()
    complex_conditions(1, 2, 3, 4, 5)
    bad_naming()
    risky_function()
