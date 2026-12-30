n=int(input())
sm=0
for i in range(n):
    s=input()
    if s[0]=='+' or s[-1]=='+':
        sm+=1
    else:
        sm-=1
print(sm)