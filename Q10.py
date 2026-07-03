#10. Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers.
 
n = int(input("Enter the number of elements: "))
numbers = []
 
for i in range(n):
    value = int(input("Enter element: "))
    numbers.append(value)
print("Input List:", numbers)

result = len(list(filter(lambda x: x % 2 == 0, numbers)))
 
print("Output:", result)