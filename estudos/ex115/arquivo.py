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
        for linha in a:
            dado = linha.split(';')
            dado[1] = dado[1].replace('\n','')
            print(f'{dado[0]:<30}{dado[1]:>4}')
    finally:
        a.close()

def cadastrar(arq,nome='Desconhecido',idade=0):
    try:
        a = open(arq,'at')
    except:
        print('Houve um erro na abertura do arquivo')
    else:
        try:
            a.write(f'{nome};{idade}\n')
        except:
            print('Houve um erro ao adicionar os dados')
        else:
            print(f'Novo registro de "{nome}" cadastrado')
            a.close()