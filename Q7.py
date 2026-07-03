#7. Write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greater than 5.

n = int(input("Enter the number of strings: "))
names = []

for i in range(n):
    value = input("Enter string: ")
    names.append(value)

print("Input List:", names)

result = list(filter(lambda x: len(x) > 5, names))

print("Output:", result)