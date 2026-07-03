#2. Write a lambda function using filter() which accepts a list of numbers and returns a list of even numbers.
 
n = int(input("Enter the number of elements: "))
 
numbers = []
 
for i in range(n):
    numbers.append(int(input("Enter element: ")))
print("Input List:", numbers)
result = list(filter(lambda x: x % 2 == 0, numbers))
 
print("Output:", result)