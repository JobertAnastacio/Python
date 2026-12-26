from rich import print

class Funcionario:
    def __init__(self,nome,setor,cargo,empresa = 'BIGs'):
        self.nome = nome
        self.setor = setor
        self.cargo = cargo
        self.empresa = empresa

    def apresentacao(self):
        return f'🤝 Olá, sou [on white]{self.nome}[/] e sou {self.cargo} do setor de {self.setor} da empresa {self.empresa}'



c1 = Funcionario('Maria','Marketing','Video Maker')
print(c1.apresentacao())

c2 = Funcionario('José', 'Finaceiro', 'Contador')
print(c2.apresentacao())
