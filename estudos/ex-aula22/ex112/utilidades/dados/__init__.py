

def leiaDinheiro(msg):
    
    while True:
        val = str(input(msg)).strip().replace(',','.')
        if val.find('.') > 0:
            val = float(val)
            break
        elif val.isnumeric() == True:
            val = int(val)
            break
        else:
            print(f'[ERRO] "{val}" é um valor invalido')
            
    return(val)