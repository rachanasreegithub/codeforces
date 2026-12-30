k, n, w = map(int,input().split())
cost = 0
for i in range(w+1):
    cost+=k*i
    
print(cost-n) if cost-n>0 else print(0)
