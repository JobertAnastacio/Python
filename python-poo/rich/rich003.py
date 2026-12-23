from rich import print
from rich.table import Table

tabela = Table(title = 'Tabela de preços')
tabela.add_column('Nome')
tabela.add_column('preço')
tabela.add_row('Notebook','2500')
tabela.add_row()
print(tabela)
