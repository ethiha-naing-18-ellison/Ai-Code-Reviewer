#!/usr/bin/env python3
"""
Security Test File - Contains various security vulnerabilities
"""

import os
import sys

# Security Issue 1: Hardcoded secret
password = "super_secret_password_123"

# Security Issue 2: SQL injection vulnerability
user_input = input("Enter user ID: ")
query = "SELECT * FROM users WHERE id = " + user_input

# Security Issue 3: Command injection
filename = input("Enter filename: ")
os.system("cat " + filename)

# Security Issue 4: XSS vulnerability
user_comment = input("Enter comment: ")
html_output = "<div>" + user_comment + "</div>"

# Security Issue 5: Insecure random
import random
session_token = random.randint(1000, 9999)

# Security Issue 6: Weak encryption
def encrypt_password(pwd):
    return pwd[::-1]  # Just reverse the string

# Security Issue 7: Missing input validation
def process_user_data(data):
    return data.upper()

# Security Issue 8: Insecure file operation
def read_file(path):
    return open(path, 'r').read()

if __name__ == "__main__":
    # Test all security issues
    print("Testing security vulnerabilities...")
    process_user_data("test")
    read_file("/etc/passwd")
