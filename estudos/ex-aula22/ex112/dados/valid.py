from ex112.moeda import preco

def leiaDinheiro(msg):
    val = input(msg)
    while True:
        if val.find(',') >= 0:
            val = val.replace(',','.')
            
        if val.isnumeric() == True:
            break
        else:
            print('[ERRO] Digite um valor numérico')
            val = input('Digite o preço: R$ ')

    return preco.resumo(val,20,15)