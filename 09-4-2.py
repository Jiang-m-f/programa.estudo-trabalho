filo=input()
classe=input()
alimrntação=input()

if filo == 'vertebrado':
    if classe == 'ave':
        if alimrntação =='carnivoro':
            print('aguia')
        elif alimrntação == 'onívoro':
            print('pomba')
    elif classe == 'mamifero':
        if alimrntação =='onívoro':
            print('homem')
        elif alimrntação == 'herbivaro':
            print('vaca')
elif filo == 'invertebrado':
    if classe == 'inseto':
        if alimrntação =='hematofago':
            print('pulga')
        elif alimrntação == 'herbivoro':
            print('lagarta')
    elif classe == 'anelideo':
        if alimrntação =='hematofago':
            print('sanguessuga')
        elif alimrntação == 'onivoro':
            print('minhoca')

# else resto diferente do inicio./if usa como "se"  / elif é "continuidade" e "entao".

