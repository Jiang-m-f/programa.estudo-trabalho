X,Y=map(int,input().split())

xadrez=[]

for linha in range(X):
    linha = input()
    xadrez.append(linha)
print(linha) 
print(xadrez[1][3])

for linha in range(X):
     for coluna in range(X):
          direção=[(-1,0),(0,-1),(+1,0),(0,+1),(-1,+1),(+1,-1),(-1,-1),(+1,+1)]
          
          for dl, dc in direção:
            nl = linha + dl
            nc = coluna + dc

            print(nl, nc)
vizinho=0 
local=[]
local.append((1,2))
local.append((1,3))
local.append((2,2))