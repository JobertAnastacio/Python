from menu import painel,select
from time import sleep
from arquivo import *
#poderia usar o leia int

arq = 'cadastro.txt'

if not arquivoExiste(arq):
    criarArquivo(arq)

def leiaInt(n):
    while True:
        try: 
            num = int(input(f'{n}'))
        except (ValueError,TypeError):
            print('\033[41m[ERRO] Digite um número inteiro Válido \033[m')
            continue
        except KeyboardInterrupt:
            print('\n\033[41m[ERRO] O Usuário escolheu não informar um numero \033[m')
            num = 0
        else:
            return num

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
                if opcao == 1:
                    select(f'Opção {opcao}')
                    lerArquivo(arq)
                    sleep(1)
                    painel(lista)
                    break
                if opcao == 2:
                    select('NOVO CADASTRO')
                    nome = str(input('Nome: ')).strip()
                    idade = leiaInt('Idade: ')
                    cadastrar(arq,nome,idade)
                    sleep(1)
                    painel(lista)
                    break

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