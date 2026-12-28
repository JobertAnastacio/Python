#declaração de classes
class Gafanhoto:
    """
        Essa classe cria uma aluno que tem nome = n, e idade = i
        Para criar um novo aluno adicione:
        variável = Gafanhoto('n', 'i')
    """
    def __init__(self,n = 'desconhecido',i = 0):#método construtor
        # atributos de instâcia
        self.nome = n
        self.idade = i
    # métodos de instâcia
    def aniverario(self):
        self.idade += 1
        
    def mensagem(self):
        if self.idade < 18:
            return f'{self.nome} ainda é menor de idade'
        if self.idade >= 18:
            return f'{self.nome} é maior de idade'
        
    def __str__(self):
        return f'{self.nome} é um aluno e tem {self.idade} anos de idade' 
    def __getstate__(self):
        return f'Estado: nome = {self.nome} ; idade = {self.idade}'
        
#declaração de objetos
g1 = Gafanhoto('José',16)
g1.aniverario()
print(g1.mensagem())
print(g1.__getstate__())