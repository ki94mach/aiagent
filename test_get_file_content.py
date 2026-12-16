from functions.get_file_content import get_file_content

print('Testing calculator/lorem.txt')
result = get_file_content("calculator", "lorem.txt")
print(f"lorem.txt length: {len(result)}")
print(f"lorem.txt truncated: {'truncated' in result}")


print('Testing calculator/main.py:')
print(get_file_content("calculator", "main.py"))

print('Testing pkg/calculator.py:')
print(get_file_content("calculator", "pkg/calculator.py"))

print('Testing /bin/cat:')
print(get_file_content("calculator", "/bin/cat"))

print('Testing pkg/does_not_exist.py:')
print(get_file_content("calculator", "pkg/does_not_exist.py"))

