#!/usr/bin/env python3
"""
Performance Test File - Contains various performance issues
"""

import time
import sys

# Performance Issue 1: Inefficient nested loops
def slow_algorithm():
    result = []
    for i in range(1000):
        for j in range(1000):
            for k in range(1000):
                result.append(i + j + k)
    return result

# Performance Issue 2: Inefficient list operations
def inefficient_list_ops():
    data = []
    for i in range(10000):
        data.append(i)
        data = data + [i]  # Creates new list each time
    return data

# Performance Issue 3: Unnecessary computations
def redundant_calculations():
    for i in range(1000):
        expensive_result = sum(range(1000))  # Calculated 1000 times
        if i % 2 == 0:
            print(expensive_result)

# Performance Issue 4: Memory inefficient
def memory_inefficient():
    large_list = [i for i in range(1000000)]  # Creates large list in memory
    return sum(large_list)

# Performance Issue 5: Inefficient string concatenation
def slow_string_concat():
    result = ""
    for i in range(10000):
        result += str(i)  # Creates new string each time
    return result

# Performance Issue 6: Unused expensive operations
def unused_expensive_ops():
    expensive_result = sum(range(1000000))  # Expensive but unused
    return "simple result"

# Performance Issue 7: Inefficient data structure usage
def inefficient_data_structure():
    data = []
    for i in range(1000):
        if i in data:  # O(n) search in list
            pass
        data.append(i)

# Performance Issue 8: Blocking operations
def blocking_operations():
    for i in range(10):
        time.sleep(1)  # Blocking operation
        print(f"Processed {i}")

if __name__ == "__main__":
    # Test all performance issues
    print("Testing performance issues...")
    slow_algorithm()
    inefficient_list_ops()
    redundant_calculations()
    memory_inefficient()
    slow_string_concat()
    unused_expensive_ops()
    inefficient_data_structure()
    blocking_operations()
