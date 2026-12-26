"""Lee páginas públicas y deja el texto limpio.  python -I -X utf8 leer.py <máx. caracteres> <url> [url...]
Lee varias a la vez. Una página que da error o pide iniciar sesión se informa y se sigue: no se fuerza la entrada."""
import sys, re, html, urllib.request
from concurrent.futures import ThreadPoolExecutor
def leer(u, n):
    try:
        r = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0', 'Accept-Language': 'es-AR'})
        t = urllib.request.urlopen(r, timeout=25).read(4_000_000).decode('utf-8', 'ignore')
    except Exception as e: return f'## {u}\nERROR {e}\n'
    t = re.sub(r'(?is)<(script|style|svg|nav|noscript)\b.*?</\1>', ' ', t)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?i)</?(p|br|li|h\d|div|tr)\b[^>]*>', '\n', t)))
    L = [l.strip() for l in re.sub(r'[ \t\xa0]+', ' ', t).split('\n')]
    return f'## {u}\n' + '\n'.join(l for l in L if len(l) > 25)[:n] + '\n'
if __name__ == '__main__':
    with ThreadPoolExecutor(6) as e: print('\n'.join(e.map(lambda u: leer(u, int(sys.argv[1])), sys.argv[2:])))
