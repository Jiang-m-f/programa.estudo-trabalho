name= input()

idade = int(input())
nota= float(input())

if idade >= 18:
    print('maior idade')
else:
    print('menor idade')

if nota >=5:
    print('aprovado')
elif nota<=4.9:
    print('recuperação')
else :
    print('reprovado')
   