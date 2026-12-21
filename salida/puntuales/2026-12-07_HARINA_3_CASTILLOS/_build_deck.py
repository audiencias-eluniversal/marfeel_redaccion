import json, os
os.chdir(r'D:\workspaces\marfeel_redaccion\salida\puntuales\2026-12-07_HARINA_3_CASTILLOS\_deck\project')
LOGO = '/_blob/21666f58f00c3a08f6d9ceae1ca4e200'
EU = '/_blob/75f933a0fb01a1f07c83a284085037b3'
EUW = '/_blob/3b96922fa37510d0ee2ac030f734bd8e'
FEED = '/_blob/f9233fa91d81ba103fdb1df95a08b49e'
HIST = '/_blob/f60cabe06f66c94c211a75447a900528'

deck = {"v": 5, "createdOnFiles": {"v": 1, "at": "2026-12-07T15:01:47Z"}, "lists": "css",
        "format": {"v": 1, "shared": ["project/deck.css"]}, "title": "Informe Harina 3 Castillos",
        "order": ["cover", "ficha", "piezas", "resultados", "cierre"],
        "sections": {"s1": {"description": "Qué se difundió y cómo", "start": "cover"},
                     "s2": {"description": "Las piezas y sus resultados", "start": "piezas"}},
        "faces": {"inter": {"family": "Inter", "href": "https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap"}},
        "designSystems": []}
json.dump(deck, open('deck.json', 'w', encoding='utf8'), ensure_ascii=False)
for f in os.listdir('slides'):
    os.remove('slides/' + f)

LG = '<img src="' + LOGO + '" alt="Logo de Harina 3 Castillos" style="position:absolute; left:0; top:0; width:240px; height:240px">'


def top(eu):
    return ('<div class="top">\n' + LG + '\n<img src="' + eu +
            '" alt="El Universal" style="position:absolute; right:0; top:50px; width:373px; height:40px">\n</div>')


def phone(src, alt, cap):
    return ('<div class="monitor" style="width:328px">\n<div class="phone" style="padding:14px"><img src="' + src +
            '" alt="' + alt + '" style="width:300px; height:560px; object-fit:cover"></div>\n'
            '<p style="font-size:44px; font-weight:800; letter-spacing:-1px; margin-top:28px">' + cap + '</p>\n</div>')


S = {}
S['cover'] = '<section id="cover" data-transition="fade">\n' + top(EU) + '''
<div style="flex:1"></div>
<div class="rule"></div>
<div class="kickrow"><div class="dot"></div><p class="kick">INFORME PUNTUAL · REDES SOCIALES</p></div>
<h1>Harina 3 Castillos en las <span class="r">redes</span> de El Universal.</h1>
<p class="sub">Campaña CPM · 165 años · Harina 3 Castillos × El Universal</p>
<aside>Informe puntual de la campaña de Harina 3 Castillos en redes sociales de El Universal, bajo la modalidad CPM.</aside>
</section>
'''
S['ficha'] = '''<section id="ficha" data-transition="fade">
<div class="kickrow"><div class="dot"></div><p class="kick">01 · FICHA</p></div>
<h2>Qué se difundió y <span class="r">cómo</span>.</h2>
<div class="cards">
<div class="card"><p class="k">Anunciante</p><p class="v">Harina 3 Castillos</p></div>
<div class="card"><p class="k">Modalidad</p><p class="v">CPM</p></div>
<div class="card"><p class="k">Canal</p><p class="v">Redes sociales de El Universal</p></div>
</div>
<div class="cards">
<div class="card"><p class="k">Piezas</p><p class="v">Anuncio en el feed y anuncio en historias</p></div>
<div class="card"><p class="k">Mensaje</p><p class="v">«165 años de tradición y confianza»</p></div>
</div>
<p class="foot">Harina 3 Castillos × El Universal</p>
<img class="brand" src="''' + EU + '''" alt="El Universal">
<aside>Datos del informe. El mensaje sale de las piezas: «Hoy celebramos con orgullo nuestras raíces y el legado de ser la empresa más antigua de Colombia. Crecemos juntos, tu historia». El periodo de la campaña no se indica porque no se tiene como dato.</aside>
</section>
'''
S['piezas'] = '''<section id="piezas" data-transition="fade">
<div class="split" style="gap:64px">
<div class="col" style="width:856px; gap:32px">
<div class="kickrow"><div class="dot"></div><p class="kick">02 · LAS PIEZAS</p></div>
<h2>Capturas de la <span class="r">campaña</span>.</h2>
<p class="note">Anuncio de Harina 3 Castillos, «165 años de tradición y confianza», publicado con El Universal como página: en el feed y en historias.</p>
</div>
''' + phone(FEED, 'Celular con el anuncio de Harina 3 Castillos en el feed', 'En el feed') + '\n' + \
    phone(HIST, 'Celular con el anuncio de Harina 3 Castillos en historias', 'En historias') + '''
</div>
<p class="foot" style="width:760px">Capturas de la campaña · Diciembre de 2026</p>
<img class="brand" src="''' + EU + '''" alt="El Universal">
<aside>Capturas del anuncio «165 años» de Harina 3 Castillos, marcado como Anuncio y publicado con El Universal como página, en el feed y en historias.</aside>
</section>
'''
S['resultados'] = '''<section id="resultados" class="alt" data-transition="fade">
<div class="kickrow"><div class="dot"></div><p class="kick">03 · RESULTADOS DE LA CAMPAÑA</p></div>
<h2>Impresiones y <span class="r">alcance</span>.</h2>
<div class="cards">
<div class="card"><p class="big r">132.348</p><p class="lab">impresiones</p></div>
<div class="card"><p class="big r">74.352</p><p class="lab">alcance</p></div>
</div>
<p class="foot">Información del rendimiento de la campaña · Harina 3 Castillos × El Universal</p>
<img class="brand" src="''' + EU + '''" alt="El Universal">
<aside>Cifras de la sección Información del rendimiento: 132.348 impresiones y 74.352 de alcance. Son las cifras entregadas de la campaña.</aside>
</section>
'''
S['cierre'] = '<section id="cierre" class="red" data-transition="fade">\n' + '''<div class="top">
''' + LG + '''
<img src="''' + EUW + '''" alt="El Universal" style="position:absolute; right:0; top:50px; width:373px; height:40px">
</div>
<div style="flex:1"></div>
<h1 style="font-size:112px">165 años de tradición y confianza.</h1>
<p class="sub">Harina 3 Castillos × El Universal</p>
<aside>Cierre del informe. La frase es el mensaje de las piezas.</aside>
</section>
'''
for k, v in S.items():
    open('slides/' + k + '.html', 'w', encoding='utf8').write(v)
print('ok', list(S))
