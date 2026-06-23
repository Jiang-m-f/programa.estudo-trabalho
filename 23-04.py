par = 0

for Number in range(5):  #range funciona responsavel as lihas nesse exemplos mas ele pode ter amplas função
    Number = int (input())
    if ((Number % 2) == 0) :
        par += 1 

print(f'{par}valores pares')