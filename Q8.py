#8. Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.
  
n = int(input("Enter the number of elements: "))
numbers = []
 
for i in range(n):
    value = int(input("Enter element: "))
    numbers.append(value)
print("Input List:", numbers)

result = list(filter(lambda x: x % 3 == 0 and x % 5 == 0, numbers))
 
print("Output:", result)