from rich import print
from rich.panel import Panel

class Produto:
    def __init__(self,nome,valor):
        self.produto = nome
        self.valor = valor
        
    def __str__(self):
        return f'O {self.produto} custa R$ {self.valor}'
    
    def etiqueta(self):
        precoformat = f'{self.valor:,.2f}'
        conteudo =  (
            f'{self.produto.center(30,' ')}'
            f'{"-"*30}'
            f'{precoformat.center(30,'.')}'
        )
        caixa = Panel(f'{conteudo}',title='Produto',width=34)
        print(caixa)

p1 = Produto('Notebook Gamer', 12_000_000)
p2 = Produto('Iphone 17 Pro Max', 7_500)
p1.etiqueta()
p2.etiqueta()


# outras formas de fazer a etiqueta

''' 
    conteudo = f'{self.produto.center(30,' ')}'
    conteudo += f'{"-"*30}'
    precoformat = f'{self.valor:,.2f}'
    conteudo += f'{precoformat.center(30,'.')}
'''
#Panel(f'{self.produto:^30}\n {'-'*30} \n {self.valor:.^30,.2f}