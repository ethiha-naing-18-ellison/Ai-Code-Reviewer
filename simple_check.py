#!/usr/bin/env python3
import requests

# Read the test file
with open('test_example/advanced_test.py', 'r') as f:
    source_code = f.read()

# Send to repair endpoint
response = requests.post('http://localhost:8000/api/repair', 
                        files={'files': ('advanced_test.py', source_code, 'text/plain')})

if response.status_code == 200:
    result = response.json()
    patched_files = result.get('patched_files', {})
    
    if 'advanced_test.py' in patched_files:
        patched_code = patched_files['advanced_test.py']
        
        # Count TODO comments
        todo_count = patched_code.count('# TODO')
        print(f"TODO comments found: {todo_count}")
        
        # Show lines with TODO
        lines = patched_code.split('\n')
        for i, line in enumerate(lines, 1):
            if '# TODO' in line:
                print(f"Line {i}: {line}")
else:
    print(f"Error: {response.status_code}")
