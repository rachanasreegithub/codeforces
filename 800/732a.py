k, r = map(int, input().split())

count = 1
while True:
    total = k * count
    last_digit = total % 10
    if last_digit == r or last_digit == 0:
        break
    count += 1

print(count)
