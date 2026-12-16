def voto(i=0):
    from datetime import date
    c = date.today().year
    idade = c - i
    if idade < 16:
        return f'Tendo {idade} anos, você não vota.'
    elif idade < 18 or idade > 65:
        return f'Tendo {idade} anos, seu voto é Opcional.'
    elif idade >= 18:
        return f'Tendo {idade} anos, seu voto é Obrigatório'
    

    

ano = int(input('Em que ano você nasceu: '))
print(voto(ano))
