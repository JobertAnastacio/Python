from rich import print
from rich.panel import Panel

class Produto:
    def __init__(self,nome,valor):
        self.produto = nome
        self.valor = valor
        
    def __str__(self):
        return f'O {self.produto} custa {self.valor}'
    
    def etiqueta(self):
        caixa = Panel(f'{self.produto:^31}\n {'-'*30} \n {self.valor:.^30,.2f}',title='Produto',width=35)
        print(caixa)

p1 = Produto('Notebook Gamer', 12000000)
p2 = Produto('Iphone 17 Pro Max', 7_500)
p1.etiqueta()
p2.etiqueta()
