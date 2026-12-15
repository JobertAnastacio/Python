def leiaInt(n):
    
    num = input(f'{n}')
    while True:
        if num.isnumeric() == True:
            num = int(num)
            break
        else:
            num = input('[ERRO] Digite um número inteiro: ')
    return num
    


numero = leiaInt('Digite um número: ')
print(f'Você acabou de digitar o número {numero}')