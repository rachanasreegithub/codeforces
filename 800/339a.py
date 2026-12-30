s=input()
count_1 = s.count('1')
count_2 = s.count('2')
count_3 = s.count('3')
result = [count_1*'1',count_2*'2',count_3*'3']
chars = [char for item in result for char in item]
print("+".join(chars))