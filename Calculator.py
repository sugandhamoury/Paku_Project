#Simple calculator

print("Hey,Welcome to Simple Calculator")
print("Select your choice :")
print("1. Summation")
print("2. Division")
print("3. Multiplication")
print("4. Subtraction")
print("5. Quite")

while True:
    choice = int(input("Hey,Enter choice like (1/2/3/4/5)"))
    if choice == 5:
        print("Thank you.Calculator is closed.")
        break
    print("Enter Two numbers :")
    num1 = int(input("Enter the first number :"))
    num2 = int(input("Enter the second number :"))
    
    if choice == 1:
        print(f"{num1} + {num2} = {num1+num2}")

    elif choice == 2:
        print(f"{num1} / {num2} = {num1/num2}")

    elif choice == 3:
        print(f"{num1} * {num2} = {num1*num2}")
    
    elif choice == 4:
        print(f"{num1} - {num2} = {num1-num2}")
