import json, os
os.chdir(r'D:\workspaces\marfeel_redaccion\salida\puntuales\2026-12-15_DEFENSORIA_DEL_PUEBLO_34277\_deck\project')
LOGO = '/_blob/7ecc897010512b8c83de446bcdd840db'
LOGOW = '/_blob/1432f4cb202c7930bf7743720bf30d59'
EU = '/_blob/5f03bbd8ba9003f7352001b7e350b8a5'
EUW = '/_blob/9d9d57f3027d08091ef3a542f0f156e9'
HIS = '/_blob/0f0b107f826624fdb296b894b13a2939'
FB = '/_blob/a837487a90b02b59467544a70f5371b5'
X = '/_blob/ab6f28174256cacb7e60faffc1239ce4'
URL = 'https://www.eluniversal.com.co/colombia/2026/12/11/trafico-de-fauna-en-colombia-mas-de-164-mil-animales-silvestres-afectados-en-cuatro-anos/'
TITULAR = 'Tráfico de fauna en Colombia: más de 164 mil animales silvestres afectados en cuatro años'

deck = {"v": 5, "createdOnFiles": {"v": 1, "at": "2026-12-15T20:49:01Z"}, "lists": "css",
        "format": {"v": 1, "shared": ["project/deck.css"]}, "title": "Informe Defensoría del Pueblo Orden 34277",
        "order": ["cover", "ficha", "nota", "instagram", "facebook", "x", "cierre"],
        "sections": {"s1": {"description": "Qué se difundió y dónde", "start": "cover"},
                     "s2": {"description": "La nota y sus resultados", "start": "nota"},
                     "s3": {"description": "La promoción en redes", "start": "instagram"}},
        "faces": {"inter": {"family": "Inter", "href": "https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap"}},
        "designSystems": []}
json.dump(deck, open('deck.json', 'w', encoding='utf8'), ensure_ascii=False)
for f in os.listdir('slides'):
    os.remove('slides/' + f)


def top(logo, eu):
    return ('<div class="top">\n<img src="' + logo + '" alt="Logo de la Defensoría del Pueblo" '
            'style="position:absolute; left:0; top:0; width:171px; height:280px">\n<img src="' + eu +
            '" alt="El Universal" style="position:absolute; right:0; top:50px; width:373px; height:40px">\n</div>')


def phone(src, alt, cap, h):
    return ('<div class="monitor" style="width:328px">\n<div class="phone" style="padding:14px"><img src="' + src +
            '" alt="' + alt + '" style="width:300px; height:' + str(h) + 'px"></div>\n'
            '<p style="font-size:44px; font-weight:800; letter-spacing:-1px; margin-top:28px">' + cap + '</p>\n</div>')


S = {}
S['cover'] = '<section id="cover" data-transition="fade">\n' + top(LOGO, EU) + '''
<div style="flex:1"></div>
<div class="rule" style="background:#004A99"></div>
<div class="kickrow"><div class="dot"></div><p class="kick">INFORME PUNTUAL · CONTENIDO DIGITAL</p></div>
<h1>Defensoría del Pueblo y el tráfico de <span class="r">fauna</span> en El Universal.</h1>
<p class="sub">Orden 34277 · Defensoría del Pueblo × El Universal</p>
<aside>Informe puntual del contenido digital de la Defensoría del Pueblo, orden 34277: la nota sobre tráfico de fauna en eluniversal.com.co y su promoción en Instagram, Facebook y X.</aside>
</section>
'''
S['ficha'] = '''<section id="ficha" data-transition="fade">
<div class="kickrow"><div class="dot"></div><p class="kick">01 · FICHA</p></div>
<h2>Qué se difundió y <span class="r">dónde</span>.</h2>
<div class="cards">
<div class="card"><p class="k">Anunciante</p><p class="v">Defensoría del Pueblo</p></div>
<div class="card"><p class="k">Orden</p><p class="v">34277</p></div>
<div class="card"><p class="k">Formato</p><p class="v">Contenido digital</p></div>
</div>
<div class="cards">
<div class="card"><p class="k">Nota</p><p class="v"><a href="''' + URL + '''">''' + TITULAR + '''</a></p></div>
<div class="card"><p class="k">Promoción en redes</p><p class="v">Historia en Instagram, publicación en Facebook y publicación en X</p></div>
</div>
<p class="foot">Defensoría del Pueblo × El Universal</p>
<img class="brand" src="''' + EU + '''" alt="El Universal">
<aside>Datos del informe. La nota se publicó el 11 de diciembre de 2026 en eluniversal.com.co. Las publicaciones de Facebook y X son del 14 de diciembre de 2026.</aside>
</section>
'''
S['nota'] = '''<section id="nota" data-transition="fade">
<div class="kickrow"><div class="dot"></div><p class="kick">02 · LA NOTA</p></div>
<h2>La nota en <span class="r">eluniversal.com.co</span>.</h2>
<div class="card" style="flex:none"><p class="k">Publicada el 11 de diciembre de 2026</p><p class="v"><a href="''' + URL + '''">''' + TITULAR + '''</a></p></div>
<div class="cards">
<div class="card"><p class="big r">153</p><p class="lab">vistas de la nota</p></div>
<div class="card"><p class="big r">133</p><p class="lab">usuarios únicos</p></div>
</div>
<p class="foot">Datos de Marfeel · del 11 al 15 de diciembre de 2026 (día en curso) · Defensoría del Pueblo × El Universal</p>
<img class="brand" src="''' + EU + '''" alt="El Universal">
<aside>Cifras de Marfeel para la URL de la nota, desde su publicación el 11 de diciembre hasta el 15 de diciembre de 2026, con el día 15 aún en curso: 153 vistas y 133 usuarios únicos (los usuarios únicos no se suman por día). Son cifras de la nota, distintas a las de cada red, y no se suman con ellas.</aside>
</section>
'''
S['instagram'] = '''<section id="instagram" data-transition="fade">
<div class="split" style="gap:64px">
<div class="col" style="width:1100px; gap:32px">
<div class="kickrow"><div class="dot"></div><p class="kick">03 · INSTAGRAM</p></div>
<h2>Una <span class="r">historia</span> para promocionar la nota.</h2>
<p class="note" style="font-size:32px">Historia de El Universal con el titular de la nota y el enlace a eluniversal.com.co.</p>
</div>
''' + phone(HIS, 'Celular con la historia de Instagram de El Universal que promociona la nota sobre tráfico de fauna', 'Historia', 586) + '''
</div>
<p class="foot" style="width:760px">Captura de la historia de El Universal</p>
<img class="brand" src="''' + EU + '''" alt="El Universal">
<aside>Historia de Instagram de El Universal para promocionar la nota. La captura no muestra cifras.</aside>
</section>
'''
S['facebook'] = '''<section id="facebook" data-transition="fade">
<div class="split" style="gap:64px">
<div class="col" style="width:880px; gap:32px">
<div class="kickrow"><div class="dot"></div><p class="kick">04 · FACEBOOK</p></div>
<h2>Una <span class="r">publicación</span> en Facebook.</h2>
<div class="cards">
<div class="card"><p class="big r">3.969</p><p class="lab">visualizaciones</p></div>
<div class="card"><p class="big r">2.775</p><p class="lab">espectadores</p></div>
</div>
</div>
<div class="monitor" style="width:672px">
<div class="bezel"><img class="shot" src="''' + FB + '''" alt="Captura de la publicación de El Universal en Facebook sobre el tráfico de fauna" style="height:340px"></div>
<div class="neck"></div>
<div class="base"></div>
</div>
</div>
<p class="foot" style="width:1100px">Publicación del 14 de diciembre de 2026 · Página de El Universal</p>
<img class="brand" src="''' + EU + '''" alt="El Universal">
<aside>Publicación en Facebook de El Universal del 14 de diciembre de 2026: 3.969 visualizaciones y 2.775 espectadores. Son métricas propias de esta publicación, no se suman con las de otras redes.</aside>
</section>
'''
S['x'] = '''<section id="x" class="alt" data-transition="fade">
<div class="split" style="gap:64px">
<div class="col" style="width:1000px; gap:32px">
<div class="kickrow"><div class="dot"></div><p class="kick">05 · X</p></div>
<h2>Una <span class="r">publicación</span> en X.</h2>
<div class="cards">
<div class="card"><p class="big r">474</p><p class="lab">visualizaciones</p></div>
</div>
</div>
<img src="''' + X + '''" alt="Captura de la publicación de @ElUniversalCtg en X sobre el tráfico de fauna" style="width:560px; height:550px; border-radius:24px; box-shadow:0 8px 32px rgba(20,22,26,0.18)">
</div>
<p class="foot" style="width:1100px">Publicación del 14 de diciembre de 2026 · @ElUniversalCtg</p>
<img class="brand" src="''' + EU + '''" alt="El Universal">
<aside>Publicación en X de @ElUniversalCtg del 14 de diciembre de 2026: 474 visualizaciones, cifra indicada para el informe. Son métricas propias de esta publicación, no se suman con las de otras redes.</aside>
</section>
'''
S['cierre'] = '<section id="cierre" class="red" data-transition="fade">\n' + top(LOGOW, EUW) + '''
<div style="flex:1"></div>
<h1 style="font-size:112px">Más de 164 mil animales silvestres afectados en cuatro años.</h1>
<p class="sub">Defensoría del Pueblo × El Universal</p>
<aside>Cierre del informe. La frase sale del titular de la nota.</aside>
</section>
'''
for k, v in S.items():
    open('slides/' + k + '.html', 'w', encoding='utf8').write(v)
print('ok', list(S))
