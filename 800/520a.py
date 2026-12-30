n = int(input())
s = input().lower()
d = {}
for i in s:
    d[i]=s.count(i)
if len(d)>=26:
    print("YES")
else:
    print("NO")