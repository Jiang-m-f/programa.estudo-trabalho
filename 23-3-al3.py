#A, B =map(float,input().split())
A, B =map(int,input().split())

if A%B == 0 or B%A == 0:
    print('Sao multiplus')
else:
    print('Nao sao multiplus')