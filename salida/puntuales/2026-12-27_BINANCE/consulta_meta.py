"""Visualizaciones en Meta de las piezas de Binance (solo lectura).

Reutiliza las credenciales del proyecto D:\\workspaces\\meta_eu (auth.json) sin copiarlas ni mostrarlas.
Salida: meta/meta_binance.json
"""
import json
import sys
from pathlib import Path

import requests

META_EU = Path(r'D:\workspaces\meta_eu')
sys.path.insert(0, str(META_EU))
import fb_load  # noqa: E402
import ig_load  # noqa: E402

REELS = {'DgiEHjyPQGf': '3887', 'DhBu9_fhY0o': '3907'}
FB_POSTS = {'1635866005232828': '3887'}
s = requests.Session()
salida = {}


def mensaje(j):
    return j.get('error', {}).get('message', 'sin datos')[:160]


# Instagram: reels
tk, ig = ig_load.creds()
url, params = f'{ig_load.API}/{ig}/media', {
    'fields': 'id,shortcode,media_product_type', 'limit': 100, 'access_token': tk,
    'since': 1795737600, 'until': 1798416000}  # 27 nov - 28 dic 2026
pendientes = dict(REELS)
while url and pendientes:
    j = ig_load.call(s, url, params)
    if 'error' in j:
        print('IG media:', mensaje(j))
        break
    for m in j.get('data', []):
        orden = pendientes.pop(m.get('shortcode'), None)
        if orden:
            ins = ig_load.call(s, f"{ig_load.API}/{m['id']}/insights", {'metric': 'views,reach', 'access_token': tk})
            vals = {x['name']: x['values'][0]['value'] for x in ins.get('data', [])}
            salida[f'reel_{orden}'] = vals or {'error': mensaje(ins)}
    url, params = j.get('paging', {}).get('next'), None
for code, orden in pendientes.items():
    print('Reel no encontrado:', code, orden)

# Facebook: publicación
ftk = fb_load.token()
for pid, orden in FB_POSTS.items():
    j = fb_load.call(s, f'{fb_load.API}/{fb_load.PAGE}_{pid}', {
        'fields': 'permalink_url,insights.metric(post_media_view)', 'access_token': ftk})
    data = j.get('insights', {}).get('data', [])
    salida[f'fb_{orden}'] = ({'post_media_view': data[0]['values'][0]['value'], 'permalink': j.get('permalink_url')}
                             if data else {'error': mensaje(j)})

dest = Path(__file__).parent / 'meta'
dest.mkdir(exist_ok=True)
(dest / 'meta_binance.json').write_text(json.dumps(salida, indent=2), encoding='utf8')
print(json.dumps(salida, indent=2))
