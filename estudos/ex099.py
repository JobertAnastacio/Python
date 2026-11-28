from time import sleep

def maior(* núm):# em vez de *núm tbm funciona lst, porém os valores eu preciso declara ja como lista[] (linha25)
    print('Analisando valores...')
    
    if len(núm) == 0:
        print(f'foram informados {len(núm)} valores')
        print(f'O maior valor foi 0')
    else:
        maiorv = núm[0]
        for c in núm:
            print(c, end =' ', flush= True)
            sleep(0.5)
            if maiorv < c:
                maiorv = c
        sleep(1)
        print(f'foram informados {len(núm)} valores')
        sleep(1)
        print(f'O maior valor foi {maiorv}')

def linha():
    print('--'*15)

linha()
# Asim seria a declaração valores = [2,9,4,5,7,1]
maior(2,9,4,5,7,1) 
linha()
maior(4,7,0)   
linha()
maior(1,2)  
linha()
maior(6) 
linha()
maior()  