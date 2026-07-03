#6. Write a lambda function using reduce() which accepts a list of numbers and returns the minimum element.
 
from functools import reduce
 
n = int(input("Enter the number of elements: "))
numbers = []
 
for i in range(n):
    value = int(input("Enter element: "))
    numbers.append(value)
print("Input List:", numbers)

result = reduce(lambda x, y: x if x < y else y, numbers)
 
print("Output:", result)