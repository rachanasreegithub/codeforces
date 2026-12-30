n = int(input())
sm=0
shapes = []
for i in range(n):
    s = input()
    shapes.append(s)
for i in shapes:
    if i=="Tetrahedron":
        sm+=4
    elif i=="Cube":
        sm+=6
    elif i=="Octahedron":
        sm+=8
    elif i=="Dodecahedron":
        sm+=12
    elif i=="Icosahedron":
        sm+=20
print(sm)