DiaA = int(input().split()[1])
HoraA,minutoA,segundoA = map(int,input().split(' : '))
#string para separar??
DiaB = int(input().split()[1])
HoraB,minutoB,segundoB = map(int,input().split(' : '))

segundos = (segundoB-segundoA)%60

segundoMaioe = segundoA>segundoB

minutos = (minutoB - minutoA-int (segundoMaioe))%60
minutoMaioe= minutoA>minutoB

horas= (HoraB-HoraA- (int(segundoMaioe) or int(minutoMaioe)))%24

HoraMaior = HoraA>HoraB
Dia = DiaB-DiaA-(int(segundoMaioe) or int (minutoMaioe) or int(HoraMaior))

print(f'{Dia}dias(s)')
print(f'{horas}horas(s)')
print(f'{minutos}minutos(s)')
print(f'{segundos}segundos(s)')