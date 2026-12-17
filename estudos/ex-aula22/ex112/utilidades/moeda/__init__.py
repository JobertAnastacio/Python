def metade(n = 0,fmt = False):
    res = n/2
    if fmt:
        return moeda(res)
    else:
        return res

def dobro(n = 0, fmt = False):
    res = n*2
    return res if format is False else moeda(res) #apenas outra forma de fazer o if
    
def aumentar(n = 0,taxa = 0,fmt = False):
    res = n + (n*(taxa/100))
    if fmt:
        return moeda(res)
    else:
        return res

def diminuir(n = 0,taxa = 0,fmt = False):
    res = n - (n*(taxa/100))
    if fmt:
        return moeda(res)
    else:
        return res

def moeda(msg = 0, moeda = 'R$'):
        return(f'{moeda} {msg:.2f}').replace('.',',')

def resumo(valor,amt=5,redu=10):
    res = valor
    print('--'*17)
    print(f'{'Resumo Valor':^32}')
    print('--'*17)
    print(f' Preço analisado:      {moeda(res):<20}')
    print(f' Dobro do Preço:       {dobro(res,True):<20}')
    print(f' Metade do Preço:      {metade(res,True):<20}')
    print(f' {amt}% de aumento:       {aumentar(res,amt,True):<20}')
    print(f' {redu}% de redução:       {aumentar(res,redu,True):<20}')
    print('--'*17)
