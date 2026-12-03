# help(print)
def contador(i,f,p):
    """
    ->  Faz uma contagem
    :param i: início da contagem
    :param f: fim da contagem
    :param p: passos da contagem
    :return: sem retorno
    """
    c = i
    while c<= f:
        print(f'{c} ',end='')
        c+=p
    print('Fim')

def soma(a = 0,b= 0,c = 0):
    """
    ->  Faz uma soma de 3 valores
    :param a: primeiro valor
    :param b: segundo valor
    :param c: terceiro valor
   
    """
    s = a+ b +c
    print(f'A soma vale {s}')

soma( )