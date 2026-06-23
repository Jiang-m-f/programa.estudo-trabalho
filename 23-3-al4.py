Lados = input().split()

A , B , C = sorted(map(float, Lados), reverse=True)#i A*A(potenciação)
if A >= (B+C):
    print(f'Nao forma triangulo')
else:
    if (A*A) == (B*B)+(C*C):
        print(f'triangulo retangulo')
    elif (A*A) > (B*B)+(C*C):
        print(f'triangulo obtusanto')
    elif (A*A) < (B*B)+(C*C):
        print(f'triangulo CUTANGULO')
    
    lados = [A, B, C]
    if lados.count(A) == 2 or lados.count(B) == 2:# contagem
        print('triangulo isoceles')
    if lados.count(A) == 3:
        print('triangulo equilatero')