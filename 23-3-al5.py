Inicio, fim = map(int, input().split())

if Inicio >= fim:
    print(f'O JOAGO DUROU {(24 - Inicio + fim) }Horas')
else:
    print(f'O JOGO DUROU{(fim- Inicio)}')