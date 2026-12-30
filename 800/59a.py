s = input()
count_upp = 0
count_low = 0
for i in s:
    if 'a'<=i<='z':
        count_low+=1
    elif 'A'<=i<='Z':
        count_upp+=1
if count_upp==count_low:
    print(s.lower())
elif count_low>count_upp:
    print(s.lower())
else:
    print(s.upper())