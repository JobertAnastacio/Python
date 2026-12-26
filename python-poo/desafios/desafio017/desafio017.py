from rich import print
from rich.panel import Panel

class Produto:
    def __init__(self,nome,valor):
        self.produto = nome
        self.valor = valor
        
    def __str__(self):
        return f'O {self.produto} custa {self.valor}'
    
    def formatacao(self,value):
        fmt = value
        return f'R$ {value}'
    
    def etiqueta(self):
        caixa = Panel(f'{self.produto:^30}\n {'-'*30} \n {self.formatacao(self.valor):.^30,.2f}',title='Produto',width=35)
        print(caixa)

p1 = Produto('Notebook Gamer', 12000000)
p1.etiqueta()
