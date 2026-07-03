#3. Write a lambda function using filter() which accepts a list of numbers and returns a list of odd numbers.
 
n = int(input("Enter the number of elements: "))
numbers = []
 
for i in range(n):
    value = int(input("Enter element: "))
    numbers.append(value)
print("Input List:", numbers)

result = list(filter(lambda x: x % 2 != 0, numbers))
 
print("Output:", result)