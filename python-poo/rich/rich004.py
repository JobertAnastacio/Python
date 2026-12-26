from rich import inspect,print

class ContaBancaria:
    """
        Cria uma conta bancária e permite fazer saques e depósitos
    """
    def __init__(self,id, nome,saldo = 0):
        self.id = id
        self.titular = nome
        self.saldo = saldo

    def __str__(self):
        return f'A conta {self.id} de {self.titular} tem R$ {self.saldo:,.2f} de saldo'

    def depositar(self,valor):
        self.saldo += valor
        print(f'Foi depositado o valor de {valor:.2f}')

    def saque(self,valor):
        if valor > self.saldo:
            print(f'saldo insuficiente para saque de valor R${valor:.2f}')
        else:
            self.saldo -= valor
            print(f'Foi sacado o valor de {valor:.2f}')

conta1 = ContaBancaria(112,'José',4000)
conta1.depositar(500)
conta1.saque(5_000)
#inspect(conta1)#tipo o help