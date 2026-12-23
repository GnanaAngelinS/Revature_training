a = [2, 1, 5, 1, 3, 2]
k = 3

total = sum(a[:k])
maximum = total

for i in range(k, len(a)):
    total = total + a[i] - a[i-k]

    if total > maximum:
        maximum = total

print(maximum)
