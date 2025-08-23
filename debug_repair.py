#!/usr/bin/env python3
"""
Debug script to check repair engines
"""

import sys
import os
sys.path.append('server')

from repair.registry import get_repair_engines

# Get all repair engines
engines = get_repair_engines()

print(f"Total repair engines loaded: {len(engines)}")
print("\nRepair engines:")
for i, engine in enumerate(engines):
    print(f"{i+1}. {engine.language} - extensions: {engine.extensions}")

# Check for Crystal specifically
crystal_engines = [e for e in engines if e.language == "crystal"]
print(f"\nCrystal engines found: {len(crystal_engines)}")
for engine in crystal_engines:
    print(f"  - {engine.language} - extensions: {engine.extensions}")

# Test Crystal repair directly
if crystal_engines:
    crystal_engine = crystal_engines[0]
    test_code = '''puts "Hello, World!"
print "Debug info"

unused_var = 42
magic_number = 1000

File.read("file.txt")
File.write("output.txt", "data")'''

    from models import Issue
    from repair.base import RepairResult
    
    result = crystal_engine.repair("test.cr", test_code, [])
    print(f"\nCrystal repair test:")
    print(f"Applied fixes: {len(result.applied_fixes)}")
    print(f"Fixes: {result.applied_fixes}")
    print(f"Modified code:\n{result.patched_text}")
else:
    print("No Crystal engine found!")
