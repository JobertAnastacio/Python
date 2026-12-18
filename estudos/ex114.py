import urllib
import urllib.request

try:
    site = urllib.request.urlopen('https://pudim.com.br/')
except urllib.error.URLError as erro:
    print(f'[ERROR] {erro}')
else:
    print('Acessado')
    print(site.read())