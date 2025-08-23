#!/usr/bin/env python3
"""
Advanced test file with complex issues that require AI-powered repair
"""

import os
import sys

# Security issues
password = "hardcoded_secret_123"
user_input = input("Enter your name: ")
query = "SELECT * FROM users WHERE name = '" + user_input + "'"

# Performance issues
def slow_function():
    result = []
    for i in range(10000):
        result.append(i * 2)
    return result

def inefficient_loop():
    items = ["a", "b", "c", "d", "e"]
    for i in range(len(items)):
        print(f"Item {i}: {items[i]}")

# Logic issues
def buggy_function(data):
    # Missing null check
    return data.process()

def error_prone_function():
    # Missing error handling
    file = open("nonexistent.txt", "r")
    content = file.read()
    file.close()
    return content

# Style and quality issues
def long_function_with_many_parameters(param1, param2, param3, param4, param5, param6, param7, param8):
    # This function is too long and has too many parameters
    unused_var = 42
    magic_number = 1000
    
    result = 0
    for i in range(magic_number):
        result += i * param1 + param2 - param3 * param4 / param5 + param6 - param7 + param8
    
    return result

# Duplicate code
def duplicate_function1():
    print("Hello")
    print("World")
    return "Hello World"

def duplicate_function2():
    print("Hello")
    print("World")
    return "Hello World"

# Complex algorithm that could be optimized
def complex_algorithm():
    data = []
    for i in range(1000):
        for j in range(1000):
            for k in range(1000):
                data.append(i + j + k)
    return data

# Main execution
if __name__ == "__main__":
    # Execute all functions to trigger issues
    slow_function()
    inefficient_loop()
    buggy_function(None)  # This will cause an error
    error_prone_function()  # This will cause an error
    long_function_with_many_parameters(1, 2, 3, 4, 5, 6, 7, 8)
    duplicate_function1()
    duplicate_function2()
    complex_algorithm()
