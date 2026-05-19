# Python Program to Transpose a Matrix

# Taking matrix size input
row = int(input("Enter number of rows: "))
col = int(input("Enter number of columns: "))

# Input Matrix
matrix = []

print("\nEnter matrix elements:")

for i in range(row):
    temp = []
    for j in range(col):
        value = int(input())
        temp.append(value)
    matrix.append(temp)

# Transpose Matrix
transpose = []

for i in range(col):
    temp = []
    for j in range(row):
        temp.append(matrix[j][i])
    transpose.append(temp)

# Display Original Matrix
print("\nOriginal Matrix:")
for i in matrix:
    print(i)

# Display Transpose Matrix
print("\nTranspose Matrix:")
for i in transpose:
    print(i)