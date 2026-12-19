from menu import painel,select
from time import sleep

#poderia usar o leia int

def menu(lista): #o valor lista é para as opções
    painel(lista)
    while True:
        try:
            opcao = int(input('Sua opção: '))
            if opcao not in range(1,(len(lista)+1)):
                print('\033[31m[ERRO] Digite uma opção válida\033[m')
                painel(lista)
            if opcao == len(lista):
                select(f'Saindo do sistema... Até logo')
                break
            for c in range(1,(len(lista)+1)):
                if c == opcao:
                    select(f'Opção {opcao}')
                    sleep(1)
                    painel(lista)
                    break

        except (TypeError,ValueError):
            # raise ValueError('Digite uma opção válida') essa poderia ser uma opção porem não serve diretamente pra esse ex, Ele cria uma exeção
            print('\033[31m[ERRO] Informe um valor numérico correto\033[m')
        except KeyboardInterrupt:
            print('\033[31m[ERRO] O usuário não informou nenhuma opção\033[m')