n, k = map(int,input().split())
total_minutes = 240-k
time_took = 0
problems = 0
for i in range(1,n+1):
    time_took += 5*i
    if total_minutes>=time_took:
        problems += 1
    else:
        break
    
print(problems)