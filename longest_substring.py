s = input()

seen = []
left = 0
maximum = 0

for right in range(len(s)):
    while s[right] in seen:
        seen.remove(s[left])
        left += 1

    seen.append(s[right])
    maximum = max(maximum, right - left + 1)

print(maximum)
