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
    

def leiaFloat(n):
    while True:
        try:
            num = float(input(f'{n}'))
            break
        except (ValueError,TypeError):
            print('\033[41m[ERRO] Digite um número Real válido\033[m')
        except KeyboardInterrupt:
            print('\n\033[41m[ERRO] O Usuário escolheu não informar um numero \033[m')
            num = 0
            break
    return num



numero = leiaInt('Digite um número inteiro: ')
numero2 = leiaFloat('Digite um número real: ')
print(f'O número Inteiro foi {numero} o número real foi {numero2}')