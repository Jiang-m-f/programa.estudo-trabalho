coelhos = sapos = ratos = total= 0

for i in range(int(input())) :
    quantidade, animal= input().split()
    total += int(quantidade)

    if animal == 'c':
        coelhos += int(quantidade)
    elif animal == 'r':
        ratos+= int(quantidade)
    elif animal =='s':
        sapos +=int(quantidade)

print(f"total: {total} cobaias")
print(f"total de coelhos:{coelhos}")
print(f"total de ratos:{ratos}")
print(f"total de sapos:{sapos}")
print(f"Porcentagem de coelhos:{((100.0/total)*coelhos):.2f}%")
print(f"Porcentagem de ratos:{((100.0/total)*ratos):.2f}%")
print(f"Porcentagem de sapos:{((100.0/total)*sapos):.2f}%")