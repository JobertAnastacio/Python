from rich.panel import Panel
from rich import print
class Gamer:
    def __init__(self,nome,nick):
        self.nome_real = nome
        self.nickname = nick
        self.lista_jogos = list()
    def __str__(self):
        return f'O Jogador "{self.nome_real}" tem o nick <{self.nickname}>'
    
    def add_favoritos(self,jogos):
        self.lista_jogos.append(f'[blue]🎮 {jogos}[/]')
        self.lista_jogos.sort()

    def ficha(self):
        alx = '\n'.join(self.lista_jogos)
        caixa = Panel(f'Nome real: [on blue]{ self.nome_real }[/]\nJogos favoritos: \n{alx}',
                      width= 50,
                      title= f'Jogador <{self.nickname}>')
        print(caixa)

j1 = Gamer('Jorge José', 'Destruction')

j1.add_favoritos('GTA')
j1.add_favoritos('Mario')
j1.add_favoritos('Far Cry')
j1.ficha()

j2 = Gamer('Larissa','Legend')
j2.add_favoritos('Stardew Valley')
j2.add_favoritos('Persona')
j2.ficha()
