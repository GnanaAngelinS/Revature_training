a, b, c, d = map(int, input().split())

max = a if a > b else b
max = max if max > c else c
max = max if max > d else d

print("Maximum:", max)
