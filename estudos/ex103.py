def ficha(n,g):
    if n == '':
        n = '<Desconhecido>'
    if g == '' or g.isnumeric() == False:
        g = 0
    return print(f'O Jogador {n} marcou {g} gols no campeonato.')



nome = str(input('Nome do Jogador: '))
gols = input('Número de gols: ')
ficha(nome,gols)