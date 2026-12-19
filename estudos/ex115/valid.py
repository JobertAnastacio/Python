from menu import painel,select
from time import sleep

#poderia usar o leia int
    
def menu(lista): #o valor lista é para as opções
    painel(lista)
    while True:
        try:
            opcao = int(input('Sua opção: '))

            if opcao == 1:
                select(f'Opção {opcao}')
                sleep(1)
                painel(lista)
            elif opcao == 2:
                select(f'Opção {opcao}')
                sleep(1)
                painel(lista)
            elif opcao == 3:
                select(f'Saindo do sistema... Até logo')
                break
            else:
                print('\033[31m[ERRO] Digite uma opção válida\033[m')
                painel(lista)
                
                
        except (TypeError,ValueError):
            # raise ValueError('Digite uma opção válida') essa poderia ser uma opção porem não serve diretamente pra esse ex, Ele cria uma exeção
            print('\033[31m[ERRO] Informe um valor numérico correto\033[m')