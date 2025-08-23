import requests

# Test Crystal repair engine
crystal_code = '''puts "Hello, World!"
print "Debug info"

unused_var = 42
magic_number = 1000

File.read("file.txt")
File.write("output.txt", "data")

my_var = "test"
my_var.some_method()

def my_function(x)
  # Missing type annotation
end

def another_function(x)
  # Missing nil check
  x.some_method()
end

def third_function(x)
  # Missing documentation
end'''

response = requests.post('http://localhost:8000/api/repair', 
                        files={'files': ('test.cr', crystal_code, 'text/plain')})

print(f'Status: {response.status_code}')
if response.status_code == 200:
    result = response.json()
    print(f'Applied fixes: {len(result.get("applied_fixes", []))}')
    print(f'Fixes: {result.get("applied_fixes", [])}')
else:
    print(f'Error: {response.text}')
