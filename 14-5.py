n= int(input())

in_= 0 
out=0
#in a entrar o i entre for/i usa no for para não da interferncia(limitar os numeros)
for i in range(n):
    x =  int(input())
    if 10<= x <= 20 :
        in_ +=1
    else:
        out += 1
print(f'{in_}in')
print(f'{out}out')
