 #1. Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number.

n = int(input("Enter the number of elements: "))
 
numbers = []
 
for i in range(n):
    value = int(input("Enter element: "))
    numbers.append(value)
print("Input List:", numbers)
    
result = list(map(lambda x: x ** 2, numbers))
 
print("Output:", result)