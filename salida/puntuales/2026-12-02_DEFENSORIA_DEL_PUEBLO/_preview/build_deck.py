import json, os
os.chdir(r'D:\workspaces\marfeel_redaccion\salida\puntuales\2026-12-02_DEFENSORIA_DEL_PUEBLO\_deck\project')
EU = '/_blob/db8be02df039e2f680cfeb3214f8ccfd'
EUW = '/_blob/4e63b76f2c6dafbe538a1df44dd37326'
REEL = '/_blob/c5e422f98a984b74845d00257b0fba19'
HIS = '/_blob/e6d41c2cc2afdbdbd9d25a4988a92eaf'
X = '/_blob/e032fc8f98749fa23e0dddde160d138b'

deck = {"v": 5, "createdOnFiles": {"v": 1, "at": "2026-12-02T20:50:00Z"}, "lists": "css",
        "format": {"v": 1, "shared": ["project/deck.css"]}, "title": "Informe Defensoría del Pueblo",
        "order": ["cover", "ficha", "instagram", "facebook", "x", "tiktok", "resumen", "cierre"],
        "sections": {"s1": {"description": "Qué se difundió y dónde", "start": "cover"},
                     "s2": {"description": "Las piezas en Instagram, Facebook, X y TikTok", "start": "instagram"},
                     "s3": {"description": "Resumen de resultados por red", "start": "resumen"}},
        "faces": {"inter": {"family": "Inter", "href": "https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap"}},
        "designSystems": []}
json.dump(deck, open('deck.json', 'w', encoding='utf8'), ensure_ascii=False)

css = open('deck.css', encoding='utf8').read()
if '.wm' not in css:
    css += "\n.wm { font-size: 44px; font-weight: 800; letter-spacing: -1px; line-height: 1.05; color: #004A99; }\n.red .wm { color: #FCFCFD; }\n"
open('deck.css', 'w', encoding='utf8').write(css)

WM = '<p class="wm" style="position:absolute; left:0; top:36px; width:600px">DEFENSORÍA<br>DEL PUEBLO</p>'


LOGO_AZUL = '/_blob/a0081f7cd82fafa6368851a7530009d1'
LOGO_BLANCO = '/_blob/d42d1d111037e746f2fc9483127affc2'


def top(eu):
    logo = LOGO_BLANCO if eu == EUW else LOGO_AZUL
    return ('<div class="top">\n<img src="' + logo + '" alt="Logo de la Defensoría del Pueblo" '
            'style="position:absolute; left:0; top:0; width:171px; height:280px">\n<img src="' + eu +
            '" alt="El Universal" style="position:absolute; right:0; top:50px; width:373px; height:40px">\n</div>')


def phone(src, alt, cap):
    return ('<div class="monitor" style="width:328px">\n<div class="phone" style="padding:14px"><img src="' + src +
            '" alt="' + alt + '" style="width:300px; height:644px"></div>\n'
            '<p style="font-size:44px; font-weight:800; letter-spacing:-1px; margin-top:28px">' + cap + '</p>\n</div>')


S = {}
S['cover'] = '<section id="cover" data-transition="fade">\n' + top(EU) + '''
<div style="flex:1"></div>
<div class="rule" style="background:#004A99"></div>
<div class="kickrow"><div class="dot"></div><p class="kick">INFORME PUNTUAL · REDES SOCIALES</p></div>
<h1>Defensoría del Pueblo en las <span class="r">redes</span> de El Universal.</h1>
<p class="sub">Instagram, Facebook, X y TikTok · Defensoría del Pueblo × El Universal</p>
<aside>Informe puntual de los contenidos de la Defensoría del Pueblo difundidos en las redes sociales de El Universal: un reel y una historia en Instagram, un reel en Facebook, un video en X y una publicación en TikTok.</aside>
</section>
'''
S['ficha'] = '''<section id="ficha" data-transition="fade">
<div class="kickrow"><div class="dot"></div><p class="kick">01 · FICHA</p></div>
<h2>Qué se difundió y <span class="r">dónde</span>.</h2>
<div class="cards">
<div class="card"><p class="k">Anunciante</p><p class="v">Defensoría del Pueblo</p></div>
<div class="card"><p class="k">Redes</p><p class="v">Instagram, Facebook, X y TikTok</p></div>
<div class="card"><p class="k">Cuentas de El Universal</p><p class="v">eluniversalctg (Instagram) y @ElUniversalCtg (X)</p></div>
</div>
<div class="cards">
<div class="card"><p class="k">Piezas</p><p class="v">Reel e historia en Instagram, reel en Facebook, video en X y publicación en TikTok</p></div>
<div class="card"><p class="k">Mensaje</p><p class="v">«¡Protege la vida, construye un buen futuro!»</p></div>
</div>
<p class="foot">Defensoría del Pueblo × El Universal</p>
<img class="brand" src="''' + EU + '''" alt="El Universal">
<aside>Datos del informe. Las cuentas salen de las capturas entregadas. El mensaje es el texto del enlace de la historia de Instagram. El periodo de publicación no se indica porque no se tiene como dato.</aside>
</section>
'''
S['instagram'] = '''<section id="instagram" data-transition="fade">
<div class="split" style="gap:64px">
<div class="col" style="width:856px; gap:32px">
<div class="kickrow"><div class="dot"></div><p class="kick">02 · INSTAGRAM</p></div>
<h2>Un reel y una <span class="r">historia</span>.</h2>
<div class="card"><p class="k">Reel</p><p class="big r">5.173</p><p class="lab">visualizaciones · 3.711 espectadores</p></div>
<div class="card"><p class="k">Historia</p><p class="big r">2.180</p><p class="lab">visualizaciones</p></div>
</div>
''' + phone(REEL, 'Celular con el reel de la Defensoría del Pueblo en la cuenta eluniversalctg', 'Reel') + '\n' + \
    phone(HIS, 'Celular con la historia de Instagram con el enlace Protege la vida, construye un buen futuro', 'Historia') + '''
</div>
<p class="foot" style="width:760px">Capturas de la cuenta eluniversalctg</p>
<img class="brand" src="''' + EU + '''" alt="El Universal">
<aside>Reel de Instagram: 5.173 visualizaciones y 3.711 espectadores. Historia: 2.180 visualizaciones. Son métricas de cada pieza, no se suman.</aside>
</section>
'''
FB = '/_blob/f8a356a765e32f7e0532239b5696b417'
S['facebook'] = '''<section id="facebook" data-transition="fade">
<div class="split" style="gap:64px">
<div class="col" style="width:1100px; gap:32px">
<div class="kickrow"><div class="dot"></div><p class="kick">03 · FACEBOOK</p></div>
<h2>Un <span class="r">reel</span> en Facebook.</h2>
<div class="card"><p class="big r">1.706</p><p class="lab">visualizaciones · 1.478 espectadores</p></div>
</div>
''' + phone(FB, 'Celular con el reel de la Defensoría del Pueblo, Ellas y ellos son una fibra esencial en el tejido vivo del país', 'Reel') + '''
</div>
<p class="foot" style="width:760px">Captura del reel</p>
<img class="brand" src="''' + EU + '''" alt="El Universal">
<aside>Reel en Facebook: 1.706 visualizaciones y 1.478 espectadores, según las cifras entregadas. Son métricas propias de este reel, no se suman con las de Instagram.</aside>
</section>
'''
S['x'] = '''<section id="x" class="alt" data-transition="fade">
<div class="split" style="gap:64px">
<div class="col" style="width:1100px; gap:32px">
<div class="kickrow"><div class="dot"></div><p class="kick">04 · X</p></div>
<h2>Un <span class="r">video</span> en X.</h2>
<div class="cards">
<div class="card"><p class="big r">294</p><p class="lab">vistas del video</p></div>
<div class="card"><p class="big r">287</p><p class="lab">impresiones del post</p></div>
</div>
<p class="note">Son dos contadores distintos de X: las vistas salen del contador junto al video y las impresiones, de las estadísticas del post.</p>
</div>
''' + phone(X, 'Celular con el video de la Defensoría del Pueblo publicado en X por @ElUniversalCtg', 'Video') + '''
</div>
<p class="foot" style="width:760px">Captura de @ElUniversalCtg</p>
<img class="brand" src="''' + EU + '''" alt="El Universal">
<aside>Post en X con video. 294 vistas del video (contador público junto al video) y 287 impresiones del post (estadísticas del post). Son contadores distintos y no se comparan entre sí.</aside>
</section>
'''
TT = '/_blob/39e62e1ae11dc2e96af4c2712ae8c380'
S['tiktok'] = '''<section id="tiktok" data-transition="fade">
<div class="split" style="gap:64px">
<div class="col" style="width:1100px; gap:32px">
<div class="kickrow"><div class="dot"></div><p class="kick">05 · TIKTOK</p></div>
<h2>Una <span class="r">publicación</span> en TikTok.</h2>
<div class="card"><p class="big r">186</p><p class="lab">visualizaciones</p></div>
</div>
''' + phone(TT, 'Celular con la publicación de la Defensoría del Pueblo en TikTok, cuenta El Universal Cartagena', 'Publicación') + '''
</div>
<p class="foot" style="width:760px">Captura de la cuenta El Universal Cartagena</p>
<img class="brand" src="''' + EU + '''" alt="El Universal">
<aside>Publicación en TikTok de la cuenta El Universal Cartagena: 186 visualizaciones. La captura indica que se publicó hace 2 días.</aside>
</section>
'''
S['resumen'] = '''<section id="resumen" data-transition="fade">
<div class="kickrow"><div class="dot"></div><p class="kick">06 · RESUMEN</p></div>
<h2>Resultados por <span class="r">red</span> y pieza.</h2>
<div class="cards">
<div class="card"><p class="k">Instagram · reel</p><p class="big r">5.173</p><p class="lab">visualizaciones · 3.711 espectadores</p></div>
<div class="card"><p class="k">Instagram · historia</p><p class="big r">2.180</p><p class="lab">visualizaciones</p></div>
<div class="card"><p class="k">Facebook · reel</p><p class="big r">1.706</p><p class="lab">visualizaciones · 1.478 espectadores</p></div>
</div>
<div class="cards">
<div class="card"><p class="k">X · video</p><p class="big r">294</p><p class="lab">vistas del video · 287 impresiones del post</p></div>
<div class="card"><p class="k">TikTok</p><p class="big r">186</p><p class="lab">visualizaciones</p></div>
</div>
<p class="foot">Defensoría del Pueblo × El Universal · cada cifra es de su propia pieza y red; no se suman</p>
<img class="brand" src="''' + EU + '''" alt="El Universal">
<aside>Resumen de las cifras entregadas por pieza y red. Las métricas son de distinta naturaleza (visualizaciones, espectadores, vistas, impresiones), por eso no se suman ni se comparan entre redes.</aside>
</section>
'''
S['cierre'] = '<section id="cierre" class="red" data-transition="fade">\n' + top(EUW) + '''
<div style="flex:1"></div>
<h1 style="font-size:112px">Protege la vida, construye un buen futuro.</h1>
<p class="sub">Defensoría del Pueblo × El Universal</p>
<aside>Cierre del informe. La frase es el mensaje de la historia de Instagram.</aside>
</section>
'''
for k, v in S.items():
    open('slides/' + k + '.html', 'w', encoding='utf8').write(v)
print('ok', list(S))
