
for r in range(1,6):
    row = list(map(int,input().split()))
    for c, val in enumerate(row,start=1):
        if val==1:
            row_1 = r
            col_1 = c
print(abs(3-col_1)+abs(3-row_1))

