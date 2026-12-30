from time import sleep

class Livro:
    def __init__(self,nome,pag,pagat=1):
        self.nome = nome
        self.paginastotais = pag
        self.pagatual = pagat
        print(f'Você acabou de abrir o livro "{self.nome}" que tem {self.paginastotais} paginas no total. Você está na página {self.pagatual}')
    
    def avançar(self,fim):
        c = 0
        if self.pagatual >= self.paginastotais:
            print('Você ja terminou o livro')
            self.pagatual = self.paginastotais
            return self.pagatual
        if self.pagatual < self.paginastotais+1: 
            self.pagatual += 1
            for self.pagatual  in range(self.pagatual,((self.pagatual+fim))):
                if self.pagatual == self.paginastotais+1:
                    break
                print(f'Pág {self.pagatual} ▶ ',end = '',flush = True)
                c += 1
                sleep(0.1)

            if self.paginastotais < self.pagatual:
                self.pagatual = self.paginastotais
            print(f'Você Avançou {c} páginas e agora está na página {self.pagatual}')
            if self.pagatual == self.paginastotais:
                print('Você chegou ao final do livro mano')
            return self.pagatual

        else:
            self.pagatual = self.paginastotais
            print(f'Você Avançou {c} páginas e agora está na páginaa {self.pagatual}')
            print('Você chegou ao final do livro mano')
            return self.pagatual 
        
        
l1 = Livro('Como ser uma pessoa melhor',20,25)
l1.avançar(5)
l1.avançar(10)
l1.avançar(10000)

