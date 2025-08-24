#!/usr/bin/env python3
"""
Test file with complex issues that need fixing
"""

import pickle
import hashlib

# Security issue 1: eval() usage
eval("print('dangerous')")

# Security issue 2: pickle.loads() usage
def unsafe_function():
    data_string = "some data"
    return pickle.loads(data_string)  # Security risk

# Syntax issue: missing indentation
def function_with_syntax_error():
    try:
        x = 1 / 0
    except Exception as e:
        print('Error')

# Performance issue: nested loops
for i in range(10):
    for j in range(10):
        for k in range(10):
            print(i, j, k)

# Unused variables
unused_var = 42
hash_value = hashlib.sha256(b'password').hexdigest()

# SQL injection issue
query = "SELECT * FROM users WHERE name = " + user_input

