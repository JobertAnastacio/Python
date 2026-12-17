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

