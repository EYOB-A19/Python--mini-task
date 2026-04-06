#compute the factorial of a number
# CODE
num = int(input("Enter a number: "))

factorial = 1

for i in range(1, num + 1):
    factorial *= i   # multiply each number

print("Factorial of", num, "is", factorial)
