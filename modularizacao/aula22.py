from uteis import fatorial,dobro,triplo #pode ficar confuso sugerido é fazer import uteis

num = int(input('Digite um valor: '))
fat = fatorial(num)
print(f'O Fatorial de {num} é {fat}')
print(f'O dobro de {num} é {dobro(num)}')
print(f'O dobro de {num} é {triplo(num)}')