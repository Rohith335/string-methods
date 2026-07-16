# Create a Python script that utilizes at least 5 different string methods (e.g., upper(), lower(), split(), replace(), find()) to perform the following tasks:
# Read a given string from user input
# Convert the string to uppercase and lowercase
# Split the string into substrings based on a specified delimiter
# Replace a specific substring with another
# Find the index of a specified character or substring within the string
# Include example use cases for each method, demonstrating their functionality
# Ensure the script is well-structured, readable, and includes proper error handling for potential exceptions
# Submit the Python script as a .py file, along with a brief report explaining the purpose and functionality of each string method used.
n=str(input("Enter a string: "))
s=n.upper()
print("Uppercase:", s)
o=n.lower()
print("Lowercase:", o)
delimiter = input("Enter a delimiter to split the string: ")
substrings = n.split(delimiter)
print("Substrings:", substrings)
old_substring = input("Enter the substring to replace: ")
new_substring = input("Enter the replacement substring: ")
replaced_string = n.replace(old_substring, new_substring)
print("String after replacement:", replaced_string)
target = input("Enter the character or substring to find: ")
index = n.find(target)
if index != -1:
    print(f"Index of '{target}': {index}")
else:
    print(f"'{target}' not found in the string.")