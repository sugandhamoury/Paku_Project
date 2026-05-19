# Python Program for List Operations
# add, append, extend & delete

# Creating a list
numbers = [10, 20, 30]

print("Original List:", numbers)

# Add element using insert()  (add at specific position)
numbers.insert(1, 15)
print("\nAfter add (insert):", numbers)

# Append element
numbers.append(40)
print("After append:", numbers)

# Extend list
numbers.extend([50, 60, 70])
print("After extend:", numbers)

# Delete element using remove()
numbers.remove(20)
print("\nAfter remove:", numbers)

# Delete element using pop()
numbers.pop()
print("After pop:", numbers)

# Delete element using del
del numbers[2]
print("After del:", numbers)

# Clear all elements
numbers.clear()
print("After clear:", numbers)