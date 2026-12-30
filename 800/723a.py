a, b, c = map(int,input().split())
first_house = min(a,b,c)
last_house = max(a,b,c)
mid_house = a+b+c - last_house - first_house
print((mid_house - first_house) + (last_house - mid_house))