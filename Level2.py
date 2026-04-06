#LEVEL  2 ( find the largest number in the list)
#CODE
# list of numbers
numbers = [20,50,60,67,90]

# assume first number is the largest
largest = numbers[0]

# loop through the list
for num in numbers:
    if num > largest:
        largest = num

# print the result
print("The largest number is:", largest)