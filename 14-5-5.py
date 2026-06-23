I=1
J=60
#while 用于在特定条件为真时持续重复执行一段代码。True它非常适合事先不知道需要重复多少次的情况，仅当条件变为假时才中断循环False。
while J>=0:
    print(f'I={I} J={J}')

    J=J-5
    I= I+3