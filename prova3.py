n1,n2= map(float,input().split(' '))

Media=(n1+n2)/(2)

if Media >=7:
    print('aprovado')
elif Media >=5 or Media <= 6.9:
    print('recuperação')
elif Media< 5 :
    print('reprovado')
