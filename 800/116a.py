n = int(input())
remaining = 0
mx_capacity = 0
for i in range(n):
    exit, entry = map(int,input().split())
    remaining = entry+remaining - exit
    mx_capacity = max(remaining, mx_capacity)
print(mx_capacity)