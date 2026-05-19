# Python Program to Implement List Operations

# Creating Lists
list1 = [10, 20, 30, 40]
list2 = [50, 60]

# Nested List
nested_list = [list1, list2]

print("List 1:", list1)
print("List 2:", list2)
print("Nested List:", nested_list)

# Length of List
print("\nLength of List1:", len(list1))

# Concatenation
new_list = list1 + list2
print("\nConcatenated List:", new_list)

# Membership
print("\nChecking Membership:")
print("20 in list1?", 20 in list1)
print("100 in list1?", 100 in list1)

# Iteration
print("\nIterating through List1:")
for item in list1:
    print(item)

# Indexing
print("\nIndexing:")
print("First element:", list1[0])
print("Last element:", list1[-1])

# Slicing
print("\nSlicing:")
print("Elements from index 1 to 3:", list1[1:3])
print("Elements from beginning to index 2:", list1[:2])
print("Elements from index 2 to end:", list1[2:])