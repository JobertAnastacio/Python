from random import randint
from time import sleep

def sorteia(lst):
    for c in range(0,5):
        lst.append(randint(1,10))
    print('Sorteando valores da lista: ',end=' ')
    for num in lst:
        print(num, end=' ',flush=True)
        sleep(0.5)
    print('FIM!')

def pares(list):
    pares = 0
    for c in list:
        if c % 2 == 0:
            pares += c
    sleep(0.5)
    print(f'A soma de todos os valores pares de {list} é {pares}')


numeros = list()
ll = list()
sorteia(ll)
pares(ll)