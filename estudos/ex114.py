import urllib
import urllib.request

try:
    requisicao = urllib.request.Request('https://pudim.com.br/', headers={'User-Agent': 'Mozilla/5.0'})
    site = urllib.request.urlopen(requisicao)
except urllib.error.URLError as erro:
    print(f'[ERROR] {erro}')
else:
    print('Acessado')
    print(site.status)