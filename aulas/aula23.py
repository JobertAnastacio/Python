# try:
#     a = int(input('Digite um numero:'))
#     b = int(input('Digite outro numero:'))
#     r = a/b
# except Exception as erro:#erro vira uma variavel
#     print(f'[Erro] o problema foi {erro.__class__}')
# else:
#     print(f'O resultado é {r}')
# finally:
#     print('volte sempre')

try:
    a = int(input('Digite um numero:'))
    b = int(input('Digite outro numero:'))
    r = a/b
except (ValueError,TypeError):
    print(f'[Erro] tivemos um problema com os tipos de dados')
except ZeroDivisionError:
    print('Não é possivel dividir por zero')
except KeyboardInterrupt:
    print('O usuário não informou os dados')
else:
    print(f'O resultado é {r:.2f}')
finally:
    print('volte sempre')