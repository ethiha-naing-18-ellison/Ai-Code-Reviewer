#!/usr/bin/env python3
"""
Test file with the exact issues mentioned by the user
"""

import pickle
import hashlib

# Issue 1: Use of eval() is dangerous (Line 10)
eval("print('dangerous')")

# Issue 2: Untrusted pickle.loads can be unsafe (Line 38)
def load_data():
    data_string = "some data"
    return pickle.loads(data_string)  # Security risk

# Issue 3: Syntax error - unexpected indent (Line 30)
def function_with_syntax_error():
    try:
        x = 1 / 0
    except Exception as e:
        print('Error')

# Issue 4: MD5 usage (weak hashing)
hash_value = hashlib.md5(b"password").hexdigest()

# Issue 5: Hardcoded API key
api_key = "sk-1234567890abcdef"

# Issue 6: SQL injection
query = "SELECT * FROM users WHERE id = " + str(result)

