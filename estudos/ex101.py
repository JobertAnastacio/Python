from datetime import date

def voto(i=0):
    idade = c - i
    if idade < 16:
        return print(f'Tendo {idade} anos, você não vota.')
    elif idade < 18 or idade > 65:
        return print(f'Tendo {idade} anos, seu voto é Opcional.')
    elif idade >= 18:
        return print(f'Tendo {idade} anos, seu voto é Obrigatório')
    

    
c = date.today().year
ano = int(input('Em que ano você nasceu: '))
voto(ano)
