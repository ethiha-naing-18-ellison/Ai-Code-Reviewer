import requests

# Test the actual Crystal test file
with open('test_example/test_example.cr', 'r') as f:
    crystal_code = f.read()

print("Testing Crystal test file...")

response = requests.post('http://localhost:8000/api/repair', 
                        files={'files': ('test_example.cr', crystal_code, 'text/plain')})

if response.status_code == 200:
    result = response.json()
    applied_fixes = result.get("meta", {}).get("applied", {}).get("test_example.cr", [])
    print(f'Applied fixes: {len(applied_fixes)}')
    print(f'Fixes: {applied_fixes}')
else:
    print(f'Error: {response.status_code}')
    print(response.text)
