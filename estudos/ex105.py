def notas(*num,sit=False):
    """
    
    """
    dados = dict()
    maior = num[0]
    menor = num[0]
    m = 0
    for c in range(0,len(num)):
        if num[c] > maior :
            maior = num[c]
        if num[c] < menor:
            menor = num[c]
        m += num[c]

    media =  m/len(num) 
    #o toatal dava pra usar sum(num) 
    dados['total'] = len(num)
    #Para o maior e menor respectivamnete dava pra usar max(num) min(num)
    dados['Maior'] = maior
    dados['Menor'] = menor
    dados['Média'] = media
    if sit:#mesmo que sit == True
        if media >= 7:
            dados['Situação'] = 'BOA'
        elif media >= 6:
            dados['Situação'] = 'RAZOÁVEL'
        else:
            dados['Situação'] = 'Ruim'

    return print(dados)

notas(3.5,2,6.5,2,7,4,sit=True)