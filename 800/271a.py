n = int(input())
i=n+1
while i>=n:
    if len(set(str(i)))!=len(str(i)):
        i+=1
    else:
        print(i)
        break