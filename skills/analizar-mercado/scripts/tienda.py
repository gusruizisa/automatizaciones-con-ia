"""Combos, más vendidos y precios públicos de una tienda online VTEX (muchos corralones, súper y cadenas argentinas).
   python -I -X utf8 tienda.py www.tienda-ejemplo.com.ar                       combos y más vendidos
   python -I -X utf8 tienda.py www.tienda-ejemplo.com.ar cemento "latex 20"    además busca esos productos
Si da ERROR, la tienda no es VTEX o no lo permite: leer la web a mano."""
import json, sys, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
D = sys.argv[1]
def pedir(t, p):
    u = f'https://{D}/api/catalog_system/pub/products/search?{p}'
    try: R = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30))
    except Exception as e: return f'\n## {t}\nERROR {e}'
    S = [f'\n## {t}']
    for x in R:
        o = x['items'][0]['sellers'][0]['commertialOffer']; a, b = o['Price'], o['ListPrice']
        c = max([i['NumberOfInstallments'] for i in o.get('Installments', []) if i.get('InterestRate') == 0] or [0])
        S.append(f"$ {a:>10,.0f}  {'-%.1f%%' % (100*(1-a/b)) if b > a else '':>7}  {c:>2} sin int.  {x['productName']}  [{x['categories'][0].strip('/')}]")
    return '\n'.join(S)
P = [('COMBOS', 'ft=combo&_from=0&_to=49'), ('MÁS VENDIDOS (web)', 'O=OrderByTopSaleDESC&_from=0&_to=39')]
P += [(q, f'ft={urllib.parse.quote(q)}&O=OrderByTopSaleDESC&_from=0&_to=9') for q in sys.argv[2:]]
with ThreadPoolExecutor(3) as e: print('\n'.join(e.map(lambda z: pedir(*z), P)))
