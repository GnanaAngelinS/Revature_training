a = [12, 45, 7, 89, 45, 67]

largest = second = float('-inf')

for i in a:
    if i > largest:
        second = largest
        largest = i
    elif i > second and i != largest:
        second = i

print(second)
