# Python Program to Sort Words in Alphabetical Order

# Taking input from user
sentence = input("Enter a sentence: ")

# Splitting sentence into words
words = sentence.split()

# Sorting words alphabetically
words.sort()

# Displaying sorted words
print("\nWords in Alphabetical Order:")

for word in words:
    print(word)