import requests
import json

# Test Crystal repair engine via API
crystal_code = '''puts "Hello, World!"
print "Debug info"

unused_var = 42
magic_number = 1000

File.read("file.txt")
File.write("output.txt", "data")'''

print("Testing Crystal repair via API...")

# First test review endpoint
review_response = requests.post('http://localhost:8000/api/review', 
                               files={'files': ('test.cr', crystal_code, 'text/plain')})

print(f'Review Status: {review_response.status_code}')
if review_response.status_code == 200:
    review_result = review_response.json()
    print(f'Review issues: {len(review_result.get("issues", []))}')
    print(f'Issues: {review_result.get("issues", [])}')

# Then test repair endpoint
repair_response = requests.post('http://localhost:8000/api/repair', 
                               files={'files': ('test.cr', crystal_code, 'text/plain')})

print(f'\nRepair Status: {repair_response.status_code}')
if repair_response.status_code == 200:
    repair_result = repair_response.json()
    print(f'Applied fixes: {len(repair_result.get("meta", {}).get("applied", {}).get("test.cr", []))}')
    print(f'Fixes: {repair_result.get("meta", {}).get("applied", {}).get("test.cr", [])}')
else:
    print(f'Error: {repair_response.text}')
