# Implement a Python function clean_string that takes a string as input, removes leading and trailing whitespaces, and converts it to lowercase.
def clean_string(s):
    return s.strip().lower()

# Write a Python function extract_substring that takes two parameters: a string and a starting index. This function should return the substring from the starting index to the end of the string.
def extract_substring(s, start_index):
    return s[start_index:]

# Create a function replace_vowels that replaces all vowels in a given string with '*'.
def replace_vowels(s):
    vowels = "aeiouAEIOU"
    for vowel in vowels:
        s = s.replace(vowel, "*")
    return s

# Use Python's built-in string method to split a given string into a list of words, assuming words are separated by spaces.
def split_words(s):
    return s.split()

# Use Python's built-in string method to join a list of strings into a single string, with each element separated by a comma.
def join_words(word_list):
    return ", ".join(word_list)

# Demonstrate the use of the join() method to concatenate elements of a list into a single string, with each element separated by a comma.
word_list = ["apple", "banana", "cherry"]
result = join_words(word_list)
print(result)  # Output: "apple, banana, cherry"

# Test each function with sample inputs and verify the outputs match the expected results.
# Testing clean_string function
print(clean_string("   Hello World!   "))  # Output: "hello world!" 

