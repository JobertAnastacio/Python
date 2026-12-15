from time import sleep

def manual(n=0):
    while True:
        print('\033[43m')
        print('~~'*15)
        print('   Sistema de ajuda PyHELP    ')
        print('~~'*15)
        print('\033[m')
        j = input('Função de ajuda ou biblioteca > ')
        sleep(1)
        print('\033[44m~~'*(18+len(j)))
        print(f'\033[44m   Acessando o Manual do comando "{j}"  ')
        print('~~'*(18+len(j)))
        print('\033[m')
        print('\033[47m')
        sleep(1)
        help(j)
        sleep(1)
        if j == 'fim':
            break
            
manual()