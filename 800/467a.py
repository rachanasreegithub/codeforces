no_of_rooms = int(input())
free_place = 0
for i in range(no_of_rooms):
    p, q = map(int,input().split())
    if p+2<=q:
        free_place+=1
print(free_place)