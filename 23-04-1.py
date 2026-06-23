par = 0
impar = 0
positivo= 0
negativo= 0

for Number in range(5):
    Number = int(input())
    if ((Number % 2)==0):
        par += 1
    else:
        impar += 1
    if (Number>0):
        positivo += 1
    elif (Number <0):
        negativo +=1

    
print(f'{par}valores pares')
print(f'{impar}valores impares')
print(f'{positivo}valores positivos')
print(f'{negativo}valores negaivos')
