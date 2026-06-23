positivo= []

for i in range(6):
    numeros= float(input())

    if numeros >0:
        positivo.append(numeros)
    

#append armazenação
print(f'{len(positivo)} valores positivos\n{(sum(positivo)/len(positivo)):.1f}')