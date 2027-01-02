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
        text = (
            f'Analisando [green] {self.nome}[/] com [blue]{self.pessoas} pessoas[/]\n'
            f'Cada Participante comerá 0.4kG e cada Kg custa R$ 82,40\n'
            f'Recomendo [blue] comprar {quantidade:.3f} Kg[/] de carne\n'
            f'O custo total será de [green]R${custotot:.2f}[/]\n'
            f'Cada pessoa deverá pagar [yellow]R${pag:.2f}[/] para participar'
        )
        caixa = Panel(f'{text}',title=f'{self.nome}', width=80)
        print(caixa)

c1 = Churrasco('Resenha',15)
c1.analisar()