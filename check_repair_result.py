#!/usr/bin/env python3
import requests
import json

# Read the test file
with open('test_example/advanced_test.py', 'r') as f:
    source_code = f.read()

# Send to repair endpoint
response = requests.post('http://localhost:8000/api/repair', 
                        files={'files': ('advanced_test.py', source_code, 'text/plain')})

if response.status_code == 200:
    result = response.json()
    
    print("=== REPAIR RESULT ===")
    print(f"Status: {result.get('status', 'unknown')}")
    
    # Check applied fixes
    applied_fixes = result.get('meta', {}).get('applied', {}).get('advanced_test.py', [])
    print(f"\nApplied fixes ({len(applied_fixes)}):")
    for fix in applied_fixes:
        print(f"- {fix}")
    
    # Check patched files
    patched_files = result.get('patched_files', {})
    if 'advanced_test.py' in patched_files:
        print(f"\n=== PATCHED CODE ===")
        patched_code = patched_files['advanced_test.py']
        print(patched_code)
        
        # Count TODO comments to see how many fixes were applied
        todo_count = patched_code.count('# TODO')
        print(f"\nTODO comments found: {todo_count}")
        
        # Show lines with TODO comments
        print(f"\n=== LINES WITH TODO COMMENTS ===")
        patched_lines = patched_code.split('\n')
        for i, line in enumerate(patched_lines, 1):
            if '# TODO' in line:
                print(f"Line {i}: {line}")
        
        # Show differences
        print(f"\n=== DIFFERENCES ===")
        original_lines = source_code.split('\n')
        
        for i, (orig, patched) in enumerate(zip(original_lines, patched_lines), 1):
            if orig != patched:
                print(f"Line {i}:")
                print(f"  Original: {orig}")
                print(f"  Patched:  {patched}")
                print()
else:
    print(f"Error: {response.status_code}")
    print(response.text)
