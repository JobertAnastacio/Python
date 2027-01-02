from rich import print
from rich.panel import Panel

class Churrasco:
    consumo_padrao:float = 0.4 
    preco_carnekg:float = 82.4

    def __init__(self,tit,p):
        self.nome = tit
        self.pessoas = p

    def quantidade_carne(self)-> float:
        return self.pessoas * Churrasco.consumo_padrao
        
    def custo_total(self)-> float:
        return self.quantidade_carne() * Churrasco.preco_carnekg

    def pagamento_individual(self) -> float:
        return self.custo_total()/self.pessoas

    def analisar(self):
        text = (
            f'Analisando [green] {self.nome}[/] com [blue]{self.pessoas} pessoas[/]\n'
            f'Cada Participante comerá {Churrasco.consumo_padrao:.3f}Kg e cada Kg custa R$ {Churrasco.preco_carnekg:.3f}\n'
            f'Recomendo [blue] comprar {self.quantidade_carne():.3f} Kg[/] de carne\n'
            f'O custo total será de [green]R${self.custo_total():.3f}[/]\n'
            f'Cada pessoa deverá pagar [yellow]R${self.pagamento_individual():.3f}[/] para participar'
        )
        caixa = Panel(f'{text}',title=f'{self.nome}', width=80)
        print(caixa)

c1 = Churrasco('Resenha',15)
c1.analisar()

c2 = Churrasco('Festa do Fim Semana',80)
c2.analisar()