def fatorial(n ,show=False):
    """
    -> Calcula o fatorial de um numero
    n: Numero para saber o fatorial
    show: mostra ou não o calculo
    return: valor fatorial de um numero n

    """
    resultado = 1
    for cont in range(n,0,-1):
        if show == True:
            print(f"{cont}", end=' ')
            if cont > 1:
                print('x',end=' ')
            else:
                print('=',end=' ')
        resultado *= cont
    return print(f'{resultado}')

fatorial(5,True)