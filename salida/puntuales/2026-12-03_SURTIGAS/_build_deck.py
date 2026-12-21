import json, os
os.chdir(r'D:\workspaces\marfeel_redaccion\salida\puntuales\2026-12-03_SURTIGAS\_deck\project')
LOGO = '/_blob/be525b0c7431988d7d6e4f05a7c56ee5'
EU = '/_blob/c55f24989bcf4358c1cd3e7a234cdc02'
EUW = '/_blob/de8cd22bce10937f62f4a2e27bdde210'
REEL = '/_blob/40b02065ca9eb999387ee624e44fa2d8'

deck = {"v": 5, "createdOnFiles": {"v": 1, "at": "2026-12-03T15:30:00Z"}, "lists": "css",
        "format": {"v": 1, "shared": ["project/deck.css"]}, "title": "Informe Surtigas",
        "order": ["cover", "ficha", "reel", "cierre"],
        "sections": {"s1": {"description": "Qué se difundió y dónde", "start": "cover"},
                     "s2": {"description": "El reel en Instagram y sus resultados", "start": "reel"}},
        "faces": {"inter": {"family": "Inter", "href": "https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap"}},
        "designSystems": []}
json.dump(deck, open('deck.json', 'w', encoding='utf8'), ensure_ascii=False)
for f in os.listdir('slides'):
    os.remove('slides/' + f)

LG = '<img src="' + LOGO + '" alt="Logo de Surtigas" style="position:absolute; left:0; top:20px; width:450px; height:200px">'


def top(eu):
    return ('<div class="top">\n' + LG + '\n<img src="' + eu +
            '" alt="El Universal" style="position:absolute; right:0; top:50px; width:373px; height:40px">\n</div>')


S = {}
S['cover'] = '<section id="cover" data-transition="fade">\n' + top(EU) + '''
<div style="flex:1"></div>
<div class="rule"></div>
<div class="kickrow"><div class="dot"></div><p class="kick">INFORME PUNTUAL · REDES SOCIALES</p></div>
<h1>Surtigas en el <span class="r">reel</span> de El Universal.</h1>
<p class="sub">Instagram · Surtigas × El Universal</p>
<aside>Informe puntual de un reel de Surtigas difundido en Instagram, en la cuenta eluniversalctg.</aside>
</section>
'''
S['ficha'] = '''<section id="ficha" data-transition="fade">
<div class="kickrow"><div class="dot"></div><p class="kick">01 · FICHA</p></div>
<h2>Qué se difundió y <span class="r">dónde</span>.</h2>
<div class="cards">
<div class="card"><p class="k">Anunciante</p><p class="v">Surtigas</p></div>
<div class="card"><p class="k">Red</p><p class="v">Instagram</p></div>
<div class="card"><p class="k">Cuenta de El Universal</p><p class="v">eluniversalctg</p></div>
</div>
<div class="cards">
<div class="card"><p class="k">Pieza</p><p class="v">Reel</p></div>
<div class="card"><p class="k">Mensaje</p><p class="v">«¡Un fraude en el servicio de gas puede terminar en una emergencia!»</p></div>
</div>
<p class="foot">Surtigas × El Universal</p>
<img class="brand" src="''' + EU + '''" alt="El Universal">
<aside>Datos del informe. La cuenta y el mensaje salen de la captura del reel (subtítulo: «¡Un fraude en el servicio de gas puede terminar en una emergencia! En Cartagena fueron detectados 261 casos entre enero…»). El periodo de publicación no se indica porque no se tiene como dato.</aside>
</section>
'''
S['reel'] = '''<section id="reel" data-transition="fade">
<div class="split" style="gap:64px">
<div class="col" style="width:1100px; gap:32px">
<div class="kickrow"><div class="dot"></div><p class="kick">02 · INSTAGRAM</p></div>
<h2>Un <span class="r">reel</span> en Instagram.</h2>
<div class="cards">
<div class="card"><p class="big r">5.127</p><p class="lab">visualizaciones</p></div>
<div class="card"><p class="big r">4.127</p><p class="lab">espectadores</p></div>
</div>
</div>
<div class="monitor" style="width:328px">
<div class="phone" style="padding:14px"><img src="''' + REEL + '''" alt="Celular con el reel de Surtigas en la cuenta eluniversalctg" style="width:300px; height:534px; object-fit:cover"></div>
<p style="font-size:44px; font-weight:800; letter-spacing:-1px; margin-top:28px">Reel</p>
</div>
</div>
<p class="foot" style="width:760px">Captura de la cuenta eluniversalctg</p>
<img class="brand" src="''' + EU + '''" alt="El Universal">
<aside>Reel de Surtigas en Instagram: 5.127 visualizaciones y 4.127 espectadores. Cifras entregadas, no salen en la captura.</aside>
</section>
'''
S['cierre'] = '<section id="cierre" class="red" data-transition="fade">\n' + '''<div class="top">
<div style="position:absolute; left:0; top:0; width:520px; height:260px; background:#FCFCFD; border-radius:24px"></div>
<img src="''' + LOGO + '''" alt="Logo de Surtigas" style="position:absolute; left:35px; top:30px; width:450px; height:200px">
<img src="''' + EUW + '''" alt="El Universal" style="position:absolute; right:0; top:50px; width:373px; height:40px">
</div>
<div style="flex:1"></div>
<h1 style="font-size:112px">Un fraude en el servicio de gas puede terminar en una emergencia.</h1>
<p class="sub">Surtigas × El Universal</p>
<aside>Cierre del informe. La frase es el inicio del subtítulo del reel.</aside>
</section>
'''
for k, v in S.items():
    open('slides/' + k + '.html', 'w', encoding='utf8').write(v)
print('ok', list(S))
