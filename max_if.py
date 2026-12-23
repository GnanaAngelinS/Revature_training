a, b, c, d = map(int, input().split())

if a > b and a > c and a > d:
    print("Maximum:", a)
elif b > c and b > d:
    print("Maximum:", b)
elif c > d:
    print("Maximum:", c)
else:
    print("Maximum:", d)
