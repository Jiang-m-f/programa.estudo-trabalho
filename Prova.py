nota=float(input())

if nota>=9 and nota<=10:
    print('excelente,aprovado')
elif nota>=7 and nota<=8.9:
    print('bom,aprovado')
elif nota >=5 and nota<= 6.9:
    print('regular,recuperação')
elif nota <=5:
    print('insuficiente,reprovado')
else:
    print('nota invalido')