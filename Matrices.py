# Python Program to Add Two Matrices

# Taking matrix size input
row = int(input("Enter number of rows: "))
col = int(input("Enter number of columns: "))

# First Matrix
print("\nEnter elements of First Matrix:")
A = []

for i in range(row):
    temp = []
    for j in range(col):
        value = int(input())
        temp.append(value)
    A.append(temp)

# Second Matrix
print("\nEnter elements of Second Matrix:")
B = []

for i in range(row):
    temp = []
    for j in range(col):
        value = int(input())
        temp.append(value)
    B.append(temp)

# Result Matrix
result = []

for i in range(row):
    temp = []
    for j in range(col):
        temp.append(A[i][j] + B[i][j])
    result.append(temp)

# Display Result
print("\nSum of Matrices:")

for i in result:
    print(i)