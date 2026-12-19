def arquivoExiste(msg):
    try:
        a = open(msg,'rt')
        a.close()

    except FileNotFoundError:
        return False
    else:
        return True

def criarArquivo(msg):
    try:
        a = open(msg,'wt+')
        a.close()
    except:
        print('Houve um erro')
    else:
        print(f'Arquivo {msg} criado com sucesso')

def lerArquivo(msg):
    try:
        a = open(msg,'rt')
    except:
        print('Não foi possivel ler o Arquivo')
    else:
        print(a.read())
