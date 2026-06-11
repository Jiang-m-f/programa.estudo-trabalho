N,Q=map(int,input().split())

matriz= []

for number in range(N):
    linha=input()
    matriz.append(linha)
print(matriz)

print(matriz[1][2])

for number in range(N):
    for colum in range(N):
        print(number,colum,matriz[number][colum])
   
