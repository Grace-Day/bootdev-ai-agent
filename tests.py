# Functions
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file

# File write tests
print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))

# Char Limit Test
#print(get_file_content("calculator", "lorem.txt"))

# File tests
# print(get_file_content("calculator", "main.py"))
# print(get_file_content("calculator", "pkg/calculator.py"))
# print(get_file_content("calculator", "/bin/cat"))
# print(get_file_content("calculator", "pkg/does_not_exist.py"))


# Dir Tests
# print (f'Result for current directory:\n{get_files_info("calculator",".")}\n')
# print (f"Result for 'pkg' directory:\n{get_files_info('calculator','pkg')}\n")
# print (f"Result for '/bin' directory:\n  {get_files_info('calculator','/bin')}\n")
# print (f"Result for '../' directory:\n  {get_files_info('calculator','../')}")