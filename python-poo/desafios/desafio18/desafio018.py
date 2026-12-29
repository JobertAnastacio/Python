from rich.panel import Panel
from rich import print

class Churrasco:
    def __init__(self,tit,p):
        self.nome = tit
        self.pessoas = p

    def analisar(self):
        quantidade = self.pessoas * 0.4
        custotot = quantidade * 82.40
        pag = custotot/self.pessoas
        caixa = Panel(f'Analisando [green] {self.nome}[/] com [blue]{self.pessoas} pessoas[/]\nCada Participante comerá 0.4kG e cada Kg custa R$ 82,40\nRecomendo [blue] comprar {quantidade:.3f}Kg[/] de carne\nO custo total será de [green]R${custotot:.2f}[/]\nCada pessoa deverá pagar [yellow]R${pag:.2f}[/]',title=f'{self.nome}', width=80)
        print(caixa)

c1 = Churrasco('Resenha',100)
c1.analisar()