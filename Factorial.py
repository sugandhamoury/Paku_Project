num = int(input("Enter the number of factorial :"))
factorial = 1
if num<0:
    print("Factorial does not exit.")
elif num==0:
    print(num ,"factorial is 1")
else:
    for i in range(1,num+1):
        factorial = factorial*i
    print(num , "factorial is",factorial)
