#declaração de classes
class Gafanhoto:
    def __init__(self):#método construtor
        # atributos de instâcia
        self.nome = ''
        self.idade = 0
    # métodos de instâcia
    def aniverario(self):
        self.idade += 1
        
    def mensagem(self):
        if self.idade == 18:
            return f'Agora {self.nome} é maior de idade'
        return  f'{self.nome} é um aluno e tem {self.idade} anos de idade'
        
#declaração de objetos
g1 = Gafanhoto()
g1.idade = 19
g1.nome = 'José'
g1.aniverario()
print(g1.mensagem())