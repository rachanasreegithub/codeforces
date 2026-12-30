n = int(input())
s = input()
start = 0
end = 1
changes = 0
while end<n:
    if s[start]==s[end]:
        end+=1
        changes+=1
    else:
        start=end
        end+=1
print(changes)
    