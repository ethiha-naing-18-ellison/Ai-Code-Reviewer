import hashlib
import ast

# Unused import that should be removed
import os

def bad_function(items=[]):  # Mutable default argument
    """Function with mutable default argument"""
    items.append("bad")
    return items

def broad_except():
    """Function with bare except"""
    try:
        x = 1 / 0
    except:  # Bare except
        print("Error")

def unreachable_code():
    """Function with unreachable code"""
    return "done"
    print("This will never execute")  # Unreachable

def use_md5():
    """Function using weak MD5"""
    return hashlib.md5("password".encode()).hexdigest()

def use_eval():
    """Function using eval"""
    return eval("2 + 2")

def use_exec():
    """Function using exec"""
    exec("print('Hello')")

# This should be removed as it's unreachable
def unreachable_function():
    pass
