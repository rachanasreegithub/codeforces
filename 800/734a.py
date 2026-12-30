n=int(input())
s=input()
a_wins=s.count('A')
d_wins=s.count('D')
if a_wins==d_wins:
    print("Friendship")
elif a_wins>d_wins:
    print("Anton")
else:
    print("Danik")