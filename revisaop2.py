X,Y=map(int,input().split())

xadrez=[]

for linha in range(X):
    linha = input()
    xadrez.append(linha)
print(linha) 
print(xadrez[1][3])

for linha in range(X):
     for coluna in range(X):
          print("atual=",linha,coluna,xadrez[linha][coluna])
          if linha>0:
               print("cima",linha-1,coluna)
          if linha <X-1:
               print("baixo=",linha+1,coluna)    
          if coluna> 0:
               print("esquerda=",linha, coluna-1)
          if coluna< X-1: 
               print("direita=",linha,coluna+1)
          if linha>0 and coluna < X-1:
               print("cima direita",linha-1,coluna+1)
          if linha <X-1 and coluna < X-1:
               print("baixo direita=",linha+1,coluna+1)    
          if linha> 0 and coluna > 0:
               print("cima esquerda=",linha-1, coluna-1)
          if linha< X-1 and coluna > 0: 
               print("baixo esquerdo=",linha+1,coluna-1)

vizinho=0 
local=[]
local.append((1,2))
local.append((1,3))
local.append((2,2))

print(local)

for linha, coluna in local:
    print(linha, coluna)