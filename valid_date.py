date = input()

d, m, y = map(int, date.split('/'))

if m >= 1 and m <= 12 and y > 0:
    if m == 2:
        if (y % 400 == 0 or (y % 4 == 0 and y % 100 != 0)):
            days = 29
        else:
            days = 28
    elif m in [4, 6, 9, 11]:
        days = 30
    else:
        days = 31

    if d >= 1 and d <= days:
        print("Valid Date")
    else:
        print("Invalid Date")
else:
    print("Invalid Date")
