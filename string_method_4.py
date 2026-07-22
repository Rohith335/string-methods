# 01. Generate a function to check whether a given string contains only alphabets.
alpha_string = "HelloWorld"
for x in alpha_string:
    if x.isalpha():
        print(f"{x} is an alphabet.")
    else:
        print(f"{x} is not an alphabet.")
# 02. Create a method to verify if a string consists solely of digits.
def is_digit(text):
    return text.isdigit()

print(is_digit("12345"))   # True
print(is_digit("123a"))    # False


# 03. Develop a function to determine if a string is alphanumeric.
def is_alphanumeric(text):
    return text.isalnum()

print(is_alphanumeric("Python123")) # True
print(is_alphanumeric("Python!"))   # False

# 04. Write a function that capitalizes the first letter of every word in a sentence.
def capitalize_words(sentence):
    return sentence.title()

print(capitalize_words("python programming is fun"))

# 05. Implement a method to count the number of words in a given sentence.
def count_words(sentence):
    return len(sentence.split())

print(count_words("Python programming is fun"))

# 06. Design a function to remove all vowels from a specified string.
def remove_vowels(text):
    vowels = "aeiouAEIOU"
    return "".join(c for c in text if c not in vowels)

print(remove_vowels("Programming"))

# 07. Construct a function to check whether a given string is a palindrome.
def is_palindrome(text):
    return text == text[::-1]

print(is_palindrome("madam"))  # True
print(is_palindrome("python")) # False

# 08. Develop a method to replace multiple spaces in a string with a single space.
import re

def normalize_spaces(text):
    return re.sub(r'\s+', ' ', text).strip()

print(normalize_spaces("Python    is   amazing"))

# 09. Create a function to convert a sentence into camelCase.
def to_camel_case(sentence):
    words = sentence.split()
    return words[0].lower() + "".join(w.capitalize() for w in words[1:])

print(to_camel_case("python programming language"))

# 10. Write a function to convert a sentence into snake_case.
def to_snake_case(sentence):
    words = sentence.split()
    return "_".join(w.lower() for w in words)

print(to_snake_case("Python Programming Language"))
