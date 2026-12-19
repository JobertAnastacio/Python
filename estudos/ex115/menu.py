def painel(lista):

    print('--'*18)
    print(f'{'MENU PRINCIPAL':^36}')
    print('--'*18)
    c = 1
    for opt in lista:
        print(f'\033[33m{c}\033[m -- \033[35m{opt}\033[m')
        c += 1
    # print('\033[33m1\033[m -- \033[35mVer pessoas cadastradas') minha versão funciona, porém nessa outra da pra add opções
    # print('\033[33m2\033[m -- \033[35mCadastrar novas pessoas')
    # print('\033[33m1\033[m -- \033[35mSair do sitema\033[m')
    print('--'*18)

def select(msg):
    print('--'*18)
    print(f'{msg:^36}')
    print('--'*18)
        