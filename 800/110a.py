n = int(input())
lucky_num = 0
while n>0:
    last_digit = n%10
    if last_digit == 7  or last_digit == 4:
        lucky_num+=1
    n//=10
if lucky_num == 7 or lucky_num == 4:
    print("YES")
else:
    print("NO")