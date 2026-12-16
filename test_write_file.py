from functions.write_file import write_file

print('Testing lorem.txt:')
print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))

print('Testing pkg/moerlorem.txt:')
print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))

print('Testing /tmp/temp.txt:')
print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
