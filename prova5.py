cidadao= int(input())

if cidadao>=0 and cidadao<=12:
    print('criança')
elif cidadao>=13 and cidadao<=17:
    print('adolecente')
elif cidadao>=18 and cidadao<=59:
    print('adulto')
elif cidadao>=60 :
    print('idoso')
elif cidadao<0:
    print('Idade inválida')