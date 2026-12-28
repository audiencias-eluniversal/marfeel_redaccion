"""Genera el deck del informe puntual Binance, orden 3887, y sus vistas previas.

python _build_deck.py [--preview]   escribe _deck/project/ y, opcional, _preview/
"""
import json
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
PROY = RAIZ / '_deck' / 'project'
(PROY / 'slides').mkdir(parents=True, exist_ok=True)

ASSETS = {
    'nativeads.jpeg': '726cdda31c1deb7aa4546e8b5cc8e8b1', 'articulo.png': '5fc55302d3422e27ae7898ec6634bac0',
    'x_post.png': 'd4bf828d3f07e253a2164dd1c652ab46',
    'fb_post.png': '7f63df204f463c34ac16fa6a6ecde1f0',
    'reel.png': 'bd8aa75fcb07f649a07b8978d98ce73e',
    'historia.jpeg': '17e5e60d6d46ad9903d074c991ef27d6',
    'whatsapp.jpeg': '4ccf3442e017a4e0517a91a102114d0d',
    'binance_logo.png': 'f5a694891a78ec5e3bfb969145ecf765',
    'binance_blanco.png': '7ddd9be045c8d348a47dc57590dc3d03',
    'eu_rojo.svg': 'f47baf333feb9d04bb5d51ef7b6059ab',
    'eu_blanco.svg': 'dd6340ca3fd7b2cd25d95cdacc12b68f',
}
A = {k: '/_blob/' + v for k, v in ASSETS.items()}

CSS = (RAIZ.parents[1] / '2026-12-07_EXPRESO_BRASILIA/_deck/project/deck.css').read_text(encoding='utf8')
(PROY / 'deck.css').write_text(CSS, encoding='utf8')

ORDEN = ['cover', 'ficha', 'articulo', 'nativeads', 'historia', 'reel', 'whatsapp', 'x', 'facebook', 'total', 'cierre']
deck = {
    "v": 5, "createdOnFiles": {"v": 1, "at": "2026-12-27T20:40:39Z"}, "lists": "css",
    "format": {"v": 1, "shared": ["project/deck.css"]},
    "title": "Informe puntual Binance · Orden 3887",
    "order": ORDEN,
    "sections": {"s1": {"description": "El contenido digital", "start": "cover"},
                 "s2": {"description": "Difusión en canales de El Universal", "start": "nativeads"},
                 "s3": {"description": "Resultados y cierre", "start": "total"}},
    "faces": {"inter": {"family": "Inter", "href": "https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap"}},
    "designSystems": [],
}
(PROY / 'deck.json').write_text(json.dumps(deck, ensure_ascii=False), encoding='utf8')

TITULO = 'Binance Pay Later: así funciona el pago a plazo con cripto'
MARCA = f'<img class="brand" src="{A["eu_rojo.svg"]}" alt="El Universal">'


def cabecera(kick, titulo):
    return (f'<div class="kickrow"><div class="dot"></div><p class="kick">{kick}</p></div>\n'
            f'<h2>{titulo}</h2>')


def celular(src, alt):
    return ('<div class="monitor" style="width:404px">\n'
            f'<div class="phone"><img src="{A[src]}" alt="{alt}" style="width:376px; height:806px; object-fit:contain"></div>\n'
            '</div>')


def ventana(src, alt, ancho, alto):
    punto = '<div style="width:14px; height:14px; border-radius:7px; background:#5A6270"></div>'
    return (f'<div class="monitor" style="width:{ancho + 16}px">\n'
            '<div class="bezel" style="border-radius:20px; padding:0 8px 8px">\n'
            f'<div style="display:flex; flex-direction:row; gap:10px; padding:14px 12px">{punto * 3}</div>\n'
            f'<img src="{A[src]}" alt="{alt}" style="width:{ancho}px; height:{alto}px; object-fit:contain; border-radius:8px; background:#FFFFFF">\n'
            '</div>\n</div>')


def monitor(src, alt, ancho, alto):
    return (f'<div class="monitor" style="width:{ancho + 32}px">\n'
            f'<div class="bezel"><img src="{A[src]}" alt="{alt}" style="width:{ancho}px; height:{alto}px; object-fit:contain; border-radius:8px"></div>\n'
            '<div class="neck"></div>\n<div class="base"></div>\n</div>')


def estrategia(ident, num, nombre, titulo, pieza, ancho_texto, vistas=None, alt=False):
    dato = ''
    if vistas:
        dato = (f'\n<p class="r" style="font-size:144px; font-weight:800; line-height:1">{vistas}</p>\n'
                '<p class="sub">visualizaciones</p>')
    clase = ' class="alt"' if alt else ''
    return f'''<section id="{ident}"{clase} data-transition="fade" style="padding:96px 128px 140px">
<div class="split" style="gap:64px; align-items:center; justify-content:space-between; height:844px">
<div class="col" style="width:{ancho_texto}px">
{cabecera(f'{num} · {nombre}', titulo)}{dato}
</div>
{pieza}
</div>
{MARCA}
<aside>{nombre.capitalize()}.</aside>
</section>
'''


S = {}
S['cover'] = f'''<section id="cover" data-transition="fade">
<div class="top">
<img src="{A['binance_logo.png']}" alt="Binance" style="position:absolute; left:0; top:0; width:270px; height:144px">
<img src="{A['eu_rojo.svg']}" alt="El Universal" style="position:absolute; right:0; top:52px; width:373px; height:40px">
</div>
<div style="flex:1"></div>
<div class="rule"></div>
<div class="kickrow"><div class="dot"></div><p class="kick">INFORME PUNTUAL · CONTENIDO DIGITAL</p></div>
<h1>Binance Pay Later en los canales de <span class="r">El Universal</span>.</h1>
<p class="sub">Orden 3887 · Binance × El Universal</p>
<aside>Informe puntual del contenido digital de Binance, orden 3887.</aside>
</section>
'''
S['ficha'] = f'''<section id="ficha" data-transition="fade">
{cabecera('01 · FICHA', 'Un contenido, <span class="r">siete</span> puntos de contacto.')}
<div class="cards">
<div class="card"><p class="k">Anunciante</p><p class="v">Binance</p></div>
<div class="card"><p class="k">Orden</p><p class="v">3887</p></div>
<div class="card"><p class="k">Formato</p><p class="v">Contenido digital</p></div>
</div>
<div class="cards">
<div class="card"><p class="k">Artículo</p><p class="v">{TITULO}</p></div>
<div class="card"><p class="k">Difusión</p><p class="v">Native Ads, historia y reel en Instagram, canal de WhatsApp, X y Facebook</p></div>
</div>
<p class="foot">Binance × El Universal</p>
{MARCA}
<aside>Los siete puntos de contacto: el artículo en eluniversal.com.co, las Native Ads, la historia y el reel en Instagram, el canal de WhatsApp, X y Facebook.</aside>
</section>
'''
S['articulo'] = estrategia('articulo', '02', 'ARTÍCULO', 'El centro es el <span class="r">artículo</span>.',
    monitor('articulo.png', 'Artículo sobre Binance Pay Later en eluniversal.com.co', 1056, 660), 520, vistas='200', alt=True)
S['nativeads'] = estrategia('nativeads', '03', 'NATIVE ADS', 'Native Ads hacia el <span class="r">artículo</span>.',
    monitor('nativeads.jpeg', 'Native Ad del artículo dentro de eluniversal.com.co', 1056, 594),
    520).replace('</h2>', '</h2>\n<p class="sub">Distribución para sumar visitas al artículo.</p>').replace(
    '<aside>Native ads.</aside>', '<aside>Native Ads: estrategia de distribución, sin estadísticas propias.</aside>')
S['historia'] = estrategia('historia', '04', 'HISTORIA', 'Historia en <span class="r">Instagram</span>.',
    celular('historia.jpeg', 'Historia de Instagram con el artículo'), 1100, vistas='1.261')
S['reel'] = estrategia('reel', '05', 'REEL', 'Reel en <span class="r">Instagram</span>.',
    monitor('reel.png', 'Reel de Instagram sobre Binance Pay Later', 1056, 660), 520, vistas='3.510', alt=True)
S['whatsapp'] = estrategia('whatsapp', '06', 'CANAL DE WHATSAPP', 'Difusión en el canal de <span class="r">WhatsApp</span>.',
    celular('whatsapp.jpeg', 'Publicación del artículo en el canal de WhatsApp de El Universal'), 1100)
S['x'] = estrategia('x', '07', 'X', 'Publicación en <span class="r">X</span>.',
    ventana('x_post.png', 'Publicación del artículo en X', 500, 804), 1000, vistas='418', alt=True)
S['facebook'] = estrategia('facebook', '08', 'FACEBOOK', 'Publicación en <span class="r">Facebook</span>.',
    ventana('fb_post.png', 'Publicación del artículo en Facebook', 612, 804), 900, vistas='3.824')


def cifra(valor, nombre):
    return f'<div class="card"><p class="big" style="font-size:88px">{valor}</p><p class="lab">{nombre}</p></div>'


S['total'] = f'''<section id="total" class="alt" data-transition="fade">
{cabecera('09 · RESULTADOS', 'Total de <span class="r">visualizaciones</span>.')}
<p class="r" style="font-size:240px; font-weight:800; line-height:1; letter-spacing:-8px">9.213</p>
<div class="cards">
{cifra('200', 'Artículo')}
{cifra('1.261', 'Historia en Instagram')}
{cifra('3.510', 'Reel en Instagram')}
{cifra('418', 'Publicación en X')}
{cifra('3.824', 'Publicación en Facebook')}
</div>
{MARCA}
<aside>Artículo: Marfeel. Reel y Facebook: API de Meta. Historia: estadísticas de Instagram. X: dato del equipo.</aside>
</section>
'''
S['cierre'] = f'''<section id="cierre" class="red" data-transition="fade">
<div class="top">
<img src="{A['binance_blanco.png']}" alt="Binance" style="position:absolute; left:0; top:20px; width:270px; height:144px">
<img src="{A['eu_blanco.svg']}" alt="El Universal" style="position:absolute; right:0; top:72px; width:373px; height:40px">
</div>
<div style="flex:1"></div>
<h1>{TITULO}.</h1>
<p class="sub">Binance × El Universal</p>
<aside>Cierre del informe.</aside>
</section>
'''
for nombre, html in S.items():
    (PROY / 'slides' / f'{nombre}.html').write_text(html, encoding='utf8')

if '--preview' in sys.argv:
    prev = RAIZ / '_preview'
    prev.mkdir(exist_ok=True)
    edge = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
    base = ('<!doctype html><meta charset=utf8><style>body{margin:0}p,h1,h2,h3{margin:0}aside{display:none}' + CSS +
            'section{width:1920px;height:1080px;box-sizing:border-box;position:relative;overflow:hidden}</style>')
    for nombre in ORDEN:
        html = S[nombre]
        for archivo, url in A.items():
            html = html.replace(url, '../_assets_deck/' + archivo)
        ruta = prev / f'{nombre}.html'
        ruta.write_text(base + html, encoding='utf8')
        subprocess.run([edge, '--headless', f'--screenshot={prev / (nombre + ".png")}',
                        '--window-size=1920,1080', ruta.as_uri()], capture_output=True)
print('ok')
