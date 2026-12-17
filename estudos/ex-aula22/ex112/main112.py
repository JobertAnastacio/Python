from dados import valid

#p = valid.leiaDinheiro('Digite o preço: R$ ')

val = input('dd: ')
val = val.replace(',','.')

print(val)
print(val.isnumeric())