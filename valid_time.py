time = input()

h, m = map(int, time.split(':'))

if h >= 0 and h <= 23 and m >= 0 and m <= 59:
    print("Valid Time")
else:
    print("Invalid Time")
