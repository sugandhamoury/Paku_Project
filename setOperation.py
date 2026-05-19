# Python Program to Illustrate Different Set Operations

# Creating Sets
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}

print("Set 1:", set1)
print("Set 2:", set2)

# Union
print("\nUnion:")
print(set1 | set2)

# Intersection
print("\nIntersection:")
print(set1 & set2)

# Difference
print("\nDifference (set1 - set2):")
print(set1 - set2)

# Symmetric Difference
print("\nSymmetric Difference:")
print(set1 ^ set2)

# Add Element
set1.add(10)
print("\nAfter Adding 10 to set1:")
print(set1)

# Remove Element
set1.remove(2)
print("\nAfter Removing 2 from set1:")
print(set1)

# Membership Test
print("\nMembership Test:")
print("3 in set1?", 3 in set1)
print("20 in set1?", 20 in set1)

# Subset and Superset
a = {1, 2}
b = {1, 2, 3, 4}

print("\nSubset Test:")
print(a.issubset(b))

print("\nSuperset Test:")
print(b.issuperset(a))