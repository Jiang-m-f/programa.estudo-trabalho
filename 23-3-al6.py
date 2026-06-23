HorasInicial,minutosInicial,Horafinal,minutofinal = map(int, input().split()) 

if HorasInicial == Horafinal and  minutosInicial == minutofinal:
        print(f'O JOGO DUROU 24 HORA(S) E 0 MINUTO(S)')

elif minutosInicial > minutofinal :
       print(f'O JOGO DUROU 24 HORA(S) E {60-( minutosInicial - minutofinal )} MINUTO(S)')

elif minutosInicial < minutofinal :
       print(f'O JOGO DUROU 24 HORA(S) E {( minutofinal-minutosInicial )} MINUTO(S)')

elif HorasInicial > Horafinal :
    if minutosInicial == minutofinal:
           print(f'O JOGO DUROU {24-(HorasInicial-Horafinal)}HORA(S) E 0 MINUTO(S)')
    elif minutosInicial > minutofinal :
       print(f'O JOGO DUROU {23- (Horafinal-HorasInicial)} HORA(S) E {60-( minutosInicial - minutofinal )} MINUTO(S)')
    elif minutosInicial < minutofinal :
       print(f'O JOGO DUROU {24-( Horafinal-HorasInicial)} HORA(S) E {(minutofinal-minutosInicial )} MINUTO(S)')

elif HorasInicial < Horafinal :
    if minutosInicial == minutofinal:
           print(f'O JOGO DUROU {(HorasInicial-Horafinal)}HORA(S) E 0 MINUTO(S)')
    elif minutosInicial > minutofinal :
       print(f'O JOGO DUROU {(Horafinal-HorasInicial)-1} HORA(S) E {60-( minutosInicial - minutofinal )} MINUTO(S)')
    elif minutosInicial < minutofinal :
       print(f'O JOGO DUROU { Horafinal-HorasInicial} HORA(S) E {( minutofinal-minutosInicial )} MINUTO(S)')
