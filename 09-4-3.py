DDD=int(input())
cidade={
    61:'Brasilia',
    71:'SALVADOR',
    11:'S.Paulo',
    21:'R.janeiro',
    32:'Juiz de fora',
    19:'campinas',
    27:'Vitoria',
    31:'Belo Horizonte',
}
if DDD in cidade:
    print(cidade[DDD])
else:
    print('DDD não cadastrado')