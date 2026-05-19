# Python Program to Remove Punctuations from a String

import string

# Taking input from user
text = input("Enter a string: ")

# Empty string to store result
result = ""

# Removing punctuations
for ch in text:
    if ch not in string.punctuation:
        result = result + ch

# Display result
print("\nString after removing punctuations:")
print(result)