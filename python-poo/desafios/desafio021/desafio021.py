from rich import print

class Caneta:
    def __init__(self,cor):
        self.cor = cor
        self.tampa = False

    def destampar(self):
        self.tampa = True

    def tampar(self):
        self.tampa = False
    
    def quebrar_linha(self,num):
        for c in range(0,num):
            print('') 
        #posso fazer sem o for assim print('\n'*num,end='')
    def escrever(self,frase):
        #como evitar essa repetição ?
        if self.tampa:
            if self.cor == 'azul':
                print(f'[blue]{frase}[/]')
            elif self.cor == 'vermelha':
                print(f'[red]{frase}[/]')
            elif self.cor == 'verde':
                print(f'[green]{frase}[/]')
        else:
            if self.cor == 'azul':
                print(f'Caneta [blue]{self.cor}[/] Tampada')
            elif self.cor == 'verde':
                print(f'Caneta [green]{self.cor}[/] Tampada')
            elif self.cor == 'vermelha':
                print(f'Caneta [red]{self.cor}[/] Tampada')
           

c1 = Caneta('vermelha')
c2 = Caneta('azul')
c1.destampar()
c1.escrever('Olá pessoal')
c2.quebrar_linha(1)
c2.escrever('Rua azul')