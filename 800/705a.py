n=int(input())
result=""
for i in range(n):
    if i%2==0:
        s1 = " hate "
    else:
        s1 = " love "
    result+="I"+s1
    if i+1!=n:
        result+="that "
    else:
        result+="it"
print(result)