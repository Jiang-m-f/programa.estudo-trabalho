numeros= [float(input()) for i in range(6)]
#[] vetor
positivos = len ([i for i in numeros if i > 0])
#len seeu função armazeana o calculo ou dados¬ i tecnicamente função do for , para não confundir  os contextos
print(f'{positivos} valores positivos')