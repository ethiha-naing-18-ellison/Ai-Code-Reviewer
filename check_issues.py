#!/usr/bin/env python3
import requests
import json

# Read the test file
with open('test_example/advanced_test.py', 'r') as f:
    source_code = f.read()

# Send to review endpoint
response = requests.post('http://localhost:8000/api/review', 
                        files={'files': ('advanced_test.py', source_code, 'text/plain')})

if response.status_code == 200:
    result = response.json()
    issues = result.get('issues', [])
    
    print(f"Found {len(issues)} issues:")
    for i, issue in enumerate(issues, 1):
        print(f"{i}. {issue['title']} (Line {issue['lineStart']})")
        if issue.get('explanation'):
            print(f"   Explanation: {issue['explanation']}")
        print()
else:
    print(f"Error: {response.status_code}")
    print(response.text)
