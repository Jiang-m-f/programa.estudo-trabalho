Salario = float(input())
#valor
porcentagem = 0
novosalario = 0
reajuste = 0

if Salario <= 400:
    porcentagem = 0.15
elif Salario <= 800:
    porcentagem = 0.12
elif Salario <= 1200:
    porcentagem = 0.10
elif Salario <= 2000:
    porcentagem = 0.07
#calculo porcentagem
else:
    porcentagem = 0.04
#calculo salario
novosalario = Salario+Salario*porcentagem
reajuste = Salario*porcentagem
#saida
print(f'NOVO SALARIO:{novosalario:.2f}')
print(f'reajuste ganho:{reajuste:.2f}')
print(f'Em porcentagem:{(porcentagem*100):.0f}%')