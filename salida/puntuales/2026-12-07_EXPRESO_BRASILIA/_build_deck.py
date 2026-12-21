import json, os
os.chdir(r'D:\workspaces\marfeel_redaccion\salida\puntuales\2026-12-07_EXPRESO_BRASILIA\_deck\project')
LOGO = '/_blob/8dad1ad7747cf892070149562a0ee0c7'
EU = '/_blob/b0b3d50f5fb0052f41196c8226bab39f'
EUW = '/_blob/7a2a63c06e3d6407d45a0a93c1e0c3f4'
FEED = '/_blob/9da91bb8db366bfd53b9b63f6c226e56'
HIST = '/_blob/6a8175e954c436ec249df624e9e52af3'

deck = {"v": 5, "createdOnFiles": {"v": 1, "at": "2026-12-07T15:04:29Z"}, "lists": "css",
        "format": {"v": 1, "shared": ["project/deck.css"]}, "title": "Informe Expreso Brasilia",
        "order": ["cover", "ficha", "piezas", "resultados", "cierre"],
        "sections": {"s1": {"description": "Qué se difundió y cómo", "start": "cover"},
                     "s2": {"description": "Las piezas y sus resultados", "start": "piezas"}},
        "faces": {"inter": {"family": "Inter", "href": "https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap"}},
        "designSystems": []}
json.dump(deck, open('deck.json', 'w', encoding='utf8'), ensure_ascii=False)
for f in os.listdir('slides'):
    os.remove('slides/' + f)

LG = '<img src="' + LOGO + '" alt="Logo de Expreso Brasilia" style="position:absolute; left:0; top:10px; width:420px; height:198px">'


def top(eu):
    return ('<div class="top">\n' + LG + '\n<img src="' + eu +
            '" alt="El Universal" style="position:absolute; right:0; top:50px; width:373px; height:40px">\n</div>')


def phone(src, alt, cap):
    return ('<div class="monitor" style="width:328px">\n<div class="phone" style="padding:14px"><img src="' + src +
            '" alt="' + alt + '" style="width:300px; height:580px; object-fit:cover"></div>\n'
            '<p style="font-size:44px; font-weight:800; letter-spacing:-1px; margin-top:28px">' + cap + '</p>\n</div>')


S = {}
S['cover'] = '<section id="cover" data-transition="fade">\n' + top(EU) + '''
<div style="flex:1"></div>
<div class="rule"></div>
<div class="kickrow"><div class="dot"></div><p class="kick">INFORME PUNTUAL · REDES SOCIALES</p></div>
<h1>Expreso Brasilia en las <span class="r">redes</span> de El Universal.</h1>
<p class="sub">Cartagena – Barranquilla por la Vía al Mar · Expreso Brasilia × El Universal</p>
<aside>Informe puntual de la campaña de Expreso Brasilia (Línea Mar) en redes sociales de El Universal.</aside>
</section>
'''
S['ficha'] = '''<section id="ficha" data-transition="fade">
<div class="kickrow"><div class="dot"></div><p class="kick">01 · FICHA</p></div>
<h2>Qué se difundió y <span class="r">cómo</span>.</h2>
<div class="cards">
<div class="card"><p class="k">Anunciante</p><p class="v">Expreso Brasilia</p></div>
<div class="card"><p class="k">Canal</p><p class="v">Redes sociales de El Universal</p></div>
<div class="card"><p class="k">Ruta</p><p class="v">Cartagena – Barranquilla por la Vía al Mar</p></div>
</div>
<div class="cards">
<div class="card"><p class="k">Piezas</p><p class="v">Anuncio en el feed y anuncio en historias</p></div>
<div class="card"><p class="k">Mensaje</p><p class="v">«Viaja 5 y el sexto viaje es gratis»</p></div>
</div>
<p class="foot">Expreso Brasilia × El Universal</p>
<img class="brand" src="''' + EU + '''" alt="El Universal">
<aside>Datos del informe, tomados de las piezas: «Viaja entre Cartagena y Barranquilla, por la Vía al Mar con Brasilia», operado por Expreso Brasilia y Línea Mar. El periodo de la campaña no se indica porque no se tiene como dato.</aside>
</section>
'''
S['piezas'] = '''<section id="piezas" data-transition="fade">
<div class="split" style="gap:64px">
<div class="col" style="width:856px; gap:32px">
<div class="kickrow"><div class="dot"></div><p class="kick">02 · LAS PIEZAS</p></div>
<h2>Capturas de la <span class="r">campaña</span>.</h2>
<p class="note">Anuncio de Expreso Brasilia con El Universal como página: en el feed y en historias.</p>
</div>
''' + phone(FEED, 'Celular con el anuncio de Expreso Brasilia en el feed', 'En el feed') + '\n' + \
    phone(HIST, 'Celular con el anuncio de Expreso Brasilia en historias', 'En historias') + '''
</div>
<p class="foot" style="width:760px">Capturas de la campaña · Diciembre de 2026</p>
<img class="brand" src="''' + EU + '''" alt="El Universal">
<aside>Capturas del anuncio de Expreso Brasilia, marcado como Anuncio, en el feed y en historias.</aside>
</section>
'''
S['resultados'] = '''<section id="resultados" class="alt" data-transition="fade">
<div class="kickrow"><div class="dot"></div><p class="kick">03 · RESULTADOS DE LA CAMPAÑA</p></div>
<h2>Impresiones, <span class="r">alcance</span> y visitas.</h2>
<div class="cards">
<div class="card"><p class="big r">121.477</p><p class="lab">impresiones</p></div>
<div class="card"><p class="big r">78.548</p><p class="lab">alcance (cuentas de Meta)</p></div>
<div class="card"><p class="big r">1.085</p><p class="lab">visitas a la página de destino</p></div>
</div>
<p class="foot">Resultados de la campaña · Expreso Brasilia × El Universal</p>
<img class="brand" src="''' + EU + '''" alt="El Universal">
<aside>Cifras entregadas de la campaña: 121.477 impresiones, 78.548 de alcance (cuentas de Meta) y 1.085 visitas a la página de destino. Cada cifra es una métrica distinta y no se suman.</aside>
</section>
'''
S['cierre'] = '<section id="cierre" class="red" data-transition="fade">\n' + '''<div class="top">
<div style="position:absolute; left:0; top:0; width:490px; height:230px; background:#FCFCFD; border-radius:24px"></div>
<img src="''' + LOGO + '''" alt="Logo de Expreso Brasilia" style="position:absolute; left:35px; top:16px; width:420px; height:198px">
<img src="''' + EUW + '''" alt="El Universal" style="position:absolute; right:0; top:50px; width:373px; height:40px">
</div>
<div style="flex:1"></div>
<h1 style="font-size:112px">Viaja entre Cartagena y Barranquilla por la Vía al Mar.</h1>
<p class="sub">Expreso Brasilia × El Universal</p>
<aside>Cierre del informe. La frase es el inicio del texto del anuncio.</aside>
</section>
'''
for k, v in S.items():
    open('slides/' + k + '.html', 'w', encoding='utf8').write(v)
print('ok')
