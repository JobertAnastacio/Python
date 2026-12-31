from rich import print
from rich.panel import Panel

class ControleRemoto:
    def __init__(self):
        self.liga = False
        self.volume = ['[on white]  ','[on white]  ','[on white]  ','[on white]  ','[on white]  [/]']
        self.canal = ['[on white] 1 [/]','[on white] 2 [/]','[on white] 3 [/]','[on white] 4 [/]','[on white] 5 [/]']    

    def controle(self):
        volume = 0
        canal = 0
        param = ''
        while True:
            if param == '0':
                break
            
            elif param == '@':
                if self.liga == False:
                    self.liga = True
                    self.canal[canal] = f'[on red] {canal+1} [/]'
                    self.volume[volume] = '[on blue]  [/]'   
                    axlvol = ''.join(self.volume)
                    axlcanal = ''.join(self.canal) 
                    tv = Panel(f'Canal =  {axlcanal}\nVolume = {axlvol}',title='TV', width=40)
                else:
                    self.liga = False
 
            if self.liga: 

                if param == '>':
                    canal += 1     
                    self.canal[canal-1] = f'[on white] {canal} [/]'
                    if canal > 4:
                        canal = 0 
                    self.canal[canal] = f'[on red] {canal+1} [/]'
                    axlcanal = ''.join(self.canal) 
                    tv = Panel(f'Canal =  {axlcanal}\nVolume = {axlvol}',title='TV', width=40)  
                elif param == '<':
                    canal -= 1
                    if canal < 0:
                        self.canal[0] = f'[on white] {1} [/]'
                        canal = 4
                        self.canal[canal] = f'[on red] {canal+1} [/]'
                    else:
                        self.canal[canal+1] = f'[on white] {canal+2} [/]'
                        self.canal[canal] = f'[on red] {canal+1} [/]'
                    axlcanal = ''.join(self.canal) 
                    tv = Panel(f'Canal =  {axlcanal}\nVolume = {axlvol}',title='TV', width=40)

                elif param == '+':
                    volume += 1
                    if volume > 4:
                        volume = 4
                    self.volume[volume] = '[on blue]  [/]'   
                    axlvol = ''.join(self.volume)
                    tv = Panel(f'Canal =  {axlcanal}\nVolume = {axlvol}',title='TV', width=40)

                elif param == '-':
                    self.volume[volume] = '[on white]  [/]'

                    if volume < 1:
                        volume = 0 
                        self.volume[volume] = '[on blue]  [/]'
                    else:
                        volume -= 1
                    axlvol = ''.join(self.volume)
                    tv = Panel(f'Canal =  {axlcanal}\nVolume = {axlvol}',title='TV', width=40)

            if self.liga == False:
                tv = Panel('    🚫[yellow] A TV está desligada [/]',title='TV', width=40)

            print(tv)
            param = str(input(f'<CH{canal+1}>  - VOL{volume+1} +  '))

           
tv = ControleRemoto()
tv.controle()