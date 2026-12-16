from time import sleep
cores = ['\033[m',#Sem cor
         '\033[43m',#Amarelo
         '\033[44m',#roxo
         '\033[47m',#cinza
         ]


def titulo(msg,cor=0):
    tam = len(msg)+4
    print(cores[cor])
    print('~'*tam)
    print(f'  {msg}  ')
    print('~'*tam)
    print(cores[0])


    
def manual(n=0):
    while True:
        titulo('Sistema de ajuda PyHELP',1)
        j = input('Função de ajuda ou biblioteca > ')
        if j.upper() == 'fim':
            break
        else:
            sleep(1)
            titulo(f'Acessando o Manual do comando "{j}"',2)
            sleep(1)
            print(cores[3])
            help(j)
            print(cores[0])
            sleep(1)
                   
manual()