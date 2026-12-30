s=input()
s1=''
if s[0].islower():
    s1=s[0].upper()+s[1:]
else:
    s1=s
print(s1)