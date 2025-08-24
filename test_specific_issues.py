#!/usr/bin/env python3
"""
Test file with the exact issues mentioned by the user
"""

import pickle

# Issue 1: Use of eval() is dangerous
eval("print('dangerous')")

# Issue 2: Untrusted pickle.loads can be unsafe
def load_data():
    data_string = "some data"
    return pickle.loads(data_string)  # Security risk

# Issue 3: Syntax error - unexpected indent
def function_with_syntax_error():
    try:
        x = 1 / 0
    except Exception as e:
        print('Error')

# Issue 4: Syntax error - expected an indented block after 'try' statement
def another_syntax_error():
    try:
        x = 1 / 0
    except Exception as e:
        print('Error')

