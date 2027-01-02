from rich import print

class Funcionario:
    #atributo de classe
    empresa = 'BIGs'

    def __init__(self,nome,setor,cargo):
        #atributo de instância
        self.nome = nome
        self.setor = setor
        self.cargo = cargo

    def apresentacao(self) -> str:
        return f'🤝 Olá, sou [on white]{self.nome}[/] e sou {self.cargo} do setor de {self.setor} da empresa {Funcionario.empresa}'#self.__clas__.empresa (uma outra forma de fazer)

Funcionario.empresa = 'Curso'

c1 = Funcionario('Maria','Marketing','Video Maker')

c1.empresa = 'Netshoes'#esse vai criar um novo atributo de instâcia,

print(c1.apresentacao())

c2 = Funcionario('José', 'Finaceiro', 'Contador')
print(c2.apresentacao())
