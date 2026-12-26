"""Genera el deck del informe puntual de la Procuraduría y sus vistas previas.

python _build_deck.py            escribe _deck/project/
python _build_deck.py --preview  además genera PNG en _preview/ con Edge headless
"""
import json
import os
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
PROY = RAIZ / '_deck' / 'project'
(PROY / 'slides').mkdir(parents=True, exist_ok=True)

ASSETS = {
    'logo_pgn.png': 'fd85dedc28850fd9ed7f133b44b44591',
    'eu_rojo.svg': 'd21a713e8e8d10ce50f6b084eeb37962',
    'eu_blanco.svg': '5ca49b005d78e1eae29a60051cd209c5',
    'ig_post.png': '726a03285ce5cd9b6737d38c55d6d6b9',
    'fb_post.png': '27e34985f1d439f7ca5878745372a18e',
    'estadisticas.png': '77c500f651d4fd87ab57d90567eb7871',
}
A = {k: '/_blob/' + v for k, v in ASSETS.items()}

CSS = (RAIZ.parent / '2026-12-07_EXPRESO_BRASILIA/_deck/project/deck.css').read_text(encoding='utf8')
(PROY / 'deck.css').write_text(CSS, encoding='utf8')

ORDEN = ['cover', 'ficha', 'piezas', 'resultados', 'cierre']
deck = {
    "v": 5, "createdOnFiles": {"v": 1, "at": "2026-12-26T17:06:51Z"}, "lists": "css",
    "format": {"v": 1, "shared": ["project/deck.css"]},
    "title": "Informe puntual Procuraduría General de la Nación",
    "order": ORDEN,
    "sections": {"s1": {"description": "Qué se publicó y dónde", "start": "cover"},
                 "s2": {"description": "Las publicaciones y sus resultados", "start": "piezas"}},
    "faces": {"inter": {"family": "Inter", "href": "https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap"}},
    "designSystems": [],
}
(PROY / 'deck.json').write_text(json.dumps(deck, ensure_ascii=False), encoding='utf8')

MARCA = f'<img class="brand" src="{A["eu_rojo.svg"]}" alt="El Universal">'
LOGO_ALT = 'Logo de la Procuraduría General de la Nación'


def monitor(src, alt, ancho, alto, pie):
    return (f'<div class="monitor" style="width:{ancho + 32}px">\n'
            f'<div class="bezel"><img src="{src}" alt="{alt}" style="width:{ancho}px; height:{alto}px; object-fit:contain; border-radius:8px"></div>\n'
            '<div class="neck"></div>\n<div class="base"></div>\n'
            f'<p style="font-size:34px; font-weight:800; margin-top:16px">{pie}</p>\n</div>')


S = {}
S['cover'] = f'''<section id="cover" data-transition="fade">
<div class="top">
<img src="{A['logo_pgn.png']}" alt="{LOGO_ALT}" style="position:absolute; left:0; top:0; width:618px; height:140px">
<img src="{A['eu_rojo.svg']}" alt="El Universal" style="position:absolute; right:0; top:50px; width:373px; height:40px">
</div>
<div style="flex:1"></div>
<div class="rule"></div>
<div class="kickrow"><div class="dot"></div><p class="kick">INFORME PUNTUAL · REDES SOCIALES</p></div>
<h1>La Procuraduría en las <span class="r">redes</span> de El Universal.</h1>
<p class="sub">#LaProcuEvoluciona · Procuraduría General de la Nación × El Universal</p>
<aside>Informe puntual de las publicaciones de la Procuraduría General de la Nación en Instagram y Facebook de El Universal.</aside>
</section>
'''
S['ficha'] = f'''<section id="ficha" data-transition="fade">
<div class="kickrow"><div class="dot"></div><p class="kick">01 · FICHA</p></div>
<h2>Qué se publicó y <span class="r">dónde</span>.</h2>
<div class="cards">
<div class="card"><p class="k">Anunciante</p><p class="v">Procuraduría General de la Nación</p></div>
<div class="card"><p class="k">Canales</p><p class="v">Instagram y Facebook de El Universal</p></div>
<div class="card"><p class="k">Fecha de publicación</p><p class="v">10 de noviembre de 2026</p></div>
</div>
<div class="cards">
<div class="card"><p class="k">Piezas</p><p class="v">Dos carruseles: uno en Instagram y otro en Facebook</p></div>
<div class="card"><p class="k">Mensaje</p><p class="v">«¿Qué tiene que ver la Procuraduría con tu vida? Más de lo que imaginas»</p></div>
</div>
<p class="foot">Procuraduría General de la Nación × El Universal</p>
{MARCA}
<aside>Datos tomados de las publicaciones: cuenta eluniversalctg en Instagram y página de El Universal en Facebook, con la etiqueta #LaProcuEvoluciona.</aside>
</section>
'''
S['piezas'] = f'''<section id="piezas" data-transition="fade" style="gap:24px">
<div class="kickrow"><div class="dot"></div><p class="kick">02 · LAS PUBLICACIONES</p></div>
<h2>Dos <span class="r">carruseles</span>, un mismo mensaje.</h2>
<div class="split" style="gap:120px; justify-content:center">
{monitor(A['ig_post.png'], 'Carrusel de la Procuraduría en la cuenta eluniversalctg de Instagram', 654, 480, 'Instagram')}
{monitor(A['fb_post.png'], 'Carrusel de la Procuraduría en la página de El Universal en Facebook', 547, 480, 'Facebook')}
</div>
<p class="foot">Publicaciones del 10 de noviembre de 2026</p>
{MARCA}
<aside>A la izquierda, el carrusel en Instagram (eluniversalctg). A la derecha, el carrusel en Facebook (El Universal), con las dos primeras láminas visibles.</aside>
</section>
'''


def cifra(valor, nombre, tam):
    return f'<div class="card"><p class="big r" style="font-size:{tam}px">{valor}</p><p class="lab">{nombre}</p></div>'


S['resultados'] = f'''<section id="resultados" class="alt" data-transition="fade">
<div class="split" style="gap:64px">
<div class="col" style="width:1180px; gap:32px">
<div class="kickrow"><div class="dot"></div><p class="kick">03 · RESULTADOS</p></div>
<h2>Instagram y Facebook, en <span class="r">conjunto</span>.</h2>
<div class="cards">
{cifra('8.728', 'visualizaciones', 112)}
{cifra('3.695', 'espectadores', 112)}
</div>
<div class="cards">
{cifra('18', 'me gusta', 72)}
{cifra('2', 'compartidos', 72)}
{cifra('5', 'visitas al perfil', 72)}
</div>
</div>
<div class="monitor" style="width:420px">
<div class="phone"><img src="{A['estadisticas.png']}" alt="Celular con las estadísticas de la publicación" style="width:392px; height:585px; object-fit:contain; background:#FFFFFF"></div>
</div>
</div>
<p class="foot" style="width:1180px">Estadísticas de la publicación · Publicación cruzada en Facebook</p>
{MARCA}
<aside>Cifras de la pantalla «Estadísticas de la publicación», marcada como publicación cruzada en Facebook: 8.728 visualizaciones y 3.695 espectadores. La captura también muestra 18 me gusta, 2 compartidos, 5 visitas al perfil, 0 comentarios, 0 reposts, 0 guardados y 0 nuevos seguidores. Cada cifra es una métrica distinta y no se suman.</aside>
</section>
'''
S['cierre'] = f'''<section id="cierre" class="red" data-transition="fade">
<div class="top">
<div style="position:absolute; left:0; top:0; width:678px; height:188px; background:#FCFCFD; border-radius:24px"></div>
<img src="{A['logo_pgn.png']}" alt="{LOGO_ALT}" style="position:absolute; left:30px; top:24px; width:618px; height:140px">
<img src="{A['eu_blanco.svg']}" alt="El Universal" style="position:absolute; right:0; top:74px; width:373px; height:40px">
</div>
<div style="flex:1"></div>
<h1>¿Qué tiene que ver la Procuraduría con tu vida? Más de lo que imaginas.</h1>
<p class="sub">Procuraduría General de la Nación × El Universal</p>
<aside>Cierre del informe. La frase es la portada del carrusel.</aside>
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
