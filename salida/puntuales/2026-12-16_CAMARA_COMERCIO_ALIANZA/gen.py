import os, json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
CAM = '/_blob/4f96698adcee26f1b070f714cf28bee4'
EU = '/_blob/bf1db6e08976754039e3c60d52625c8d'
IMP = '/_blob/af7ec7c1a21618499a35356959077537'
CINTA = '/_blob/78ffc072de19bf1f4cb4865a2b3caeb1'
FOOT = 'Cámara de Comercio de Cartagena × El Universal · Informe de alianza · Diciembre 2026'
SRC = 'Fuente: hoja de resultados de la alianza (Marfeel e Instagram) · todos los contenidos en el anexo'
BRAND = '<img class="brand" src="%s" alt="El Universal">' % EU


def sec(i, body, cls=''):
    c = (' class="%s"' % cls) if cls else ''
    return '<section id="%s"%s data-transition="fade">\n%s\n</section>\n' % (i, c, body)


def kick(t):
    return '<div class="kickrow"><div class="dot"></div><p class="kick">%s</p></div>' % t


S = {}

S['cover'] = sec('cover', '''<div class="top">
<img src="%s" alt="Logo de la Cámara de Comercio de Cartagena" style="position:absolute; left:0; top:0; width:140px; height:140px; object-fit:contain">
<img src="%s" alt="El Universal" style="position:absolute; right:0; top:50px; width:373px; height:40px">
</div>
<div style="flex:1"></div>
<div class="rule"></div>
%s
<h1>Contar el <span class="r">progreso</span> que se construye en Bolívar.</h1>
<p class="sub">Cámara de Comercio de Cartagena × El Universal · Artículos del 10 de mayo al 11 de diciembre de 2026</p>
<aside>Informe de la alianza entre la Cámara de Comercio de Cartagena y El Universal, con los datos de la hoja de resultados. Reúne 43 contenidos: 30 artículos en eluniversal.com.co, 11 piezas en Instagram, una página impresa y el registro fotográfico del cubrimiento del CISE Zona Norte. El cubrimiento especial de la apertura del CISE Santa Rosa abarca ahora 6 de esos contenidos.</aside>''' % (CAM, EU, kick('INFORME DE ALIANZA · DICIEMBRE 2026').replace('<div class="kickrow">', '<div class="kickrow">', 1)))
# la portada original pone kickrow dentro de su propio contenedor
S['cover'] = S['cover']

S['ficha'] = sec('ficha', '''%s
<h2>Qué contamos y <span class="r">dónde</span>.</h2>
<div class="cards">
<div class="card"><p class="k">Alianza</p><p class="v">Cámara de Comercio de Cartagena y El Universal</p></div>
<div class="card"><p class="k">Periodo de los artículos</p><p class="v">10 de mayo al 11 de diciembre de 2026</p></div>
<div class="card"><p class="k">Contenidos</p><p class="v">43 en total, en dos bloques: informe general (37) y cubrimiento del CISE Santa Rosa (6)</p></div>
</div>
<div class="cards">
<div class="card"><p class="k">Web</p><p class="v">30 artículos en eluniversal.com.co</p></div>
<div class="card"><p class="k">Instagram</p><p class="v">11 piezas entre reels y una publicación</p></div>
<div class="card"><p class="k">Impreso y fotos</p><p class="v">Una página del periódico y 68 fotografías del CISE Zona Norte</p></div>
</div>
<p class="foot">%s</p>
%s
<aside>Los 43 contenidos son los de la hoja de la alianza. El cubrimiento especial de la apertura del CISE Santa Rosa abarca los contenidos 22 a 27: dos artículos, dos piezas de Instagram, la página impresa y el registro fotográfico. Los contenidos 28 a 43 quedaron fuera de ese bloque y se cuentan en el informe general. Las cifras web y de Instagram son las de la hoja.</aside>''' % (kick('01 · FICHA DE LA ALIANZA'), FOOT, BRAND))

S['resultados'] = sec('resultados', '''%s
<h2>La alianza sumó <span class="r">21.077</span> visitas en la web y <span class="r">162.148</span> visualizaciones en Instagram.</h2>
<div class="cards">
<div class="card"><p class="big r">30</p><p class="lab">artículos publicados en eluniversal.com.co</p></div>
<div class="card"><p class="big">21.077</p><p class="lab">visitas a esos artículos</p></div>
</div>
<div class="cards">
<div class="card"><p class="big r">162.148</p><p class="lab">visualizaciones en Instagram, en 11 piezas</p></div>
<div class="card"><p class="big">3.468</p><p class="lab">interacciones en esas 11 piezas</p></div>
</div>
<p class="foot">%s</p>
%s
<aside>Visitas: suma de los 30 artículos (20.411 del informe general y 666 del cubrimiento CISE). Visualizaciones: suma de las 11 piezas de Instagram (120.113 del informe general y 42.035 del cubrimiento CISE). Interacciones: 2.950 del informe general y 518 del cubrimiento CISE. No se muestran usuarios únicos ni alcance totales porque no se pueden sumar entre artículos o piezas sin repetir personas.</aside>''' % (kick('02 · RESULTADOS'), FOOT, BRAND))

S['web-general'] = sec('web-general', '''%s
<h2>28 artículos sumaron <span class="r">20.411</span> visitas.</h2>
<div class="split">
<div class="col" style="width:520px">
<div class="card"><p class="big r">20.411</p><p class="lab">visitas</p></div>
<div class="card"><p class="big">28</p><p class="lab">artículos del informe general</p></div>
</div>
<table class="tbl" style="width:1116px">
<tr><th style="width:64%%">Los 5 más leídos</th><th style="width:18%%">Visitas</th><th style="width:18%%">Usuarios</th></tr>
<tr><td>Mi barrio en datos, para abrir un negocio</td><td>1.719</td><td>1.178</td></tr>
<tr><td>Extorsión telefónica en Bolívar</td><td>1.494</td><td>1.186</td></tr>
<tr><td>Crédito de ‘Mi Empresa Avanza’</td><td>1.422</td><td>997</td></tr>
<tr><td>9 empresas buscan proveedores en China</td><td>1.421</td><td>1.164</td></tr>
<tr><td>Cámara de Comercio e IXEL Moda</td><td>1.327</td><td>1.124</td></tr>
</table>
</div>
<p class="foot">%s</p>
%s
<aside>Artículos del informe general: los contenidos 1 a 19 y 28 a 42 que son artículos web (15 y 13). Las visitas suman 20.411 (10.433 y 9.978). Los usuarios únicos no se suman entre artículos. El detalle de los 28 artículos está en los anexos A y B.</aside>''' % (kick('03 · INFORME GENERAL · WEB'), SRC, BRAND))

S['ig-general'] = sec('ig-general', '''%s
<h2>9 piezas, <span class="r">120.113</span> visualizaciones.</h2>
<div class="cards">
<div class="card"><p class="num">03 · REEL</p><h3>Lanzamiento de la alianza</h3><p class="big r">23.032</p><p class="t">visualizaciones · 13.811 de alcance</p></div>
<div class="card"><p class="num">13 · REEL</p><h3>Asociaciones circulares</h3><p class="big">21.255</p><p class="t">visualizaciones · 12.624 de alcance</p></div>
<div class="card"><p class="num">21 · REEL</p><h3>Mi barrio en datos</h3><p class="big">14.250</p><p class="t">visualizaciones · 7.968 de alcance</p></div>
</div>
<div class="card"><p class="k">Las 9 piezas del informe general juntas</p><p class="v">120.113 visualizaciones · 2.950 interacciones</p></div>
<p class="foot">%s</p>
%s
<aside>Las nueve piezas son el lanzamiento de la alianza, la inauguración de Expocaribe, el reel de emprendedor y empresario, asociaciones circulares, jornada e-commerce, Mi barrio en datos, el reel de extorsión, el de Bancoldex y el de Yudis Valdez con Morezion. Se destacan las tres con más visualizaciones; el número delante de cada una es el de la hoja. El alcance no se suma entre piezas.</aside>''' % (kick('03 · INFORME GENERAL · INSTAGRAM'), SRC, BRAND))

S['cise'] = sec('cise', '''<div class="split" style="height:824px; gap:56px">
<div class="col" style="width:760px; gap:36px">
%s
<h2>Apertura del <span class="r">CISE Santa Rosa</span>.</h2>
<p class="sub">Este bloque reúne 6 contenidos: dos artículos, dos piezas de Instagram, la página impresa y el registro fotográfico.</p>
<div class="cards">
<div class="card" style="padding:28px"><p class="big r" style="font-size:64px">2</p><p class="lab">artículos</p></div>
<div class="card" style="padding:28px"><p class="big" style="font-size:64px">2</p><p class="lab">piezas en Instagram</p></div>
<div class="card" style="padding:28px"><p class="big" style="font-size:64px">68</p><p class="lab">fotografías</p></div>
</div>
</div>
<img class="photo" src="%s" alt="Autoridades cortan la cinta en la inauguración del CISE Santa Rosa" style="width:848px; height:824px">
</div>
<p class="foot">%s</p>
%s
<aside>El cubrimiento especial abarca ahora los contenidos 22 a 27 de la hoja: la nota de la nueva sede en Santa Rosa de Lima, el reel del drone, la nota de sociales de la inauguración, la galería en Instagram, la página impresa y el registro fotográfico. Foto: registro fotográfico del CISE Zona Norte.</aside>''' % (kick('04 · CUBRIMIENTO ESPECIAL'), CINTA, FOOT, BRAND))

S['cise-web'] = sec('cise-web', '''%s
<h2>2 artículos sumaron <span class="r">666</span> visitas.</h2>
<div class="split">
<div class="col" style="width:520px">
<div class="card"><p class="big r">666</p><p class="lab">visitas</p></div>
<div class="card"><p class="big">2</p><p class="lab">artículos del cubrimiento</p></div>
</div>
<table class="tbl" style="width:1116px">
<tr><th style="width:64%%">Los 2 artículos</th><th style="width:18%%">Visitas</th><th style="width:18%%">Usuarios</th></tr>
<tr><td>Nueva sede en Santa Rosa de Lima: estos son los servicios</td><td>465</td><td>419</td></tr>
<tr><td>Sociales: inauguración del CISE</td><td>201</td><td>171</td></tr>
</table>
</div>
<p class="foot">%s</p>
%s
<aside>Contenidos 22 y 24 de la hoja. Los artículos que antes se contaban en este bloque y hoy están en el informe general son los contenidos 28 a 43.</aside>''' % (kick('04 · CUBRIMIENTO CISE · WEB'), SRC, BRAND))

S['impreso'] = sec('impreso', '''<div class="split" style="height:824px; gap:64px">
<img src="%s" alt="Página 5 de la sección Cartagena de El Universal del 25 de julio de 2026" style="width:606px; height:824px; object-fit:contain; border-radius:12px">
<div class="col" style="width:994px; gap:20px">
%s
<h2>También en el <span class="r">periódico</span>.</h2>
<div class="card" style="padding:28px"><p class="k">Edición</p><p class="v" style="font-size:30px">Sábado 25 de julio de 2026, sección Cartagena, página 5</p></div>
<div class="card" style="padding:28px"><p class="k">Nota</p><p class="v" style="font-size:30px">«Nueva sede de la Cámara de Comercio en Santa Rosa de Lima», de Paola León Salas, con fotos de Luis Herrán</p></div>
<div class="card" style="padding:28px"><p class="k">En la web</p><p class="v" style="font-size:30px">La nota «Nueva sede… estos son los servicios» sumó 465 visitas y 419 usuarios únicos</p></div>
</div>
</div>
<p class="foot">%s</p>
%s
<aside>Página impresa publicada en El Universal como parte del compromiso de la alianza. Cierra con la nota «Este artículo hace parte de la alianza entre la Cámara de Comercio de Cartagena y El Universal». No se incluyen cifras de circulación porque no se tienen.</aside>''' % (IMP, kick('04 · PÁGINA IMPRESA'), FOOT, BRAND))

S['ig-cise'] = sec('ig-cise', '''%s
<h2>2 piezas, <span class="r">42.035</span> visualizaciones.</h2>
<div class="cards">
<div class="card"><p class="num">25 · CARRUSEL</p><h3>Galería de la inauguración</h3><p class="big r" style="font-size:96px">27.963</p><p class="t">visualizaciones · 16.389 de alcance · 367 interacciones</p></div>
<div class="card"><p class="num">23 · REEL</p><h3>Drone EU: llegar al CISE</h3><p class="big" style="font-size:96px">14.072</p><p class="t">visualizaciones · 7.984 de alcance · 151 interacciones</p></div>
</div>
<div class="card"><p class="k">Las 2 piezas del cubrimiento juntas</p><p class="v">42.035 visualizaciones · 518 interacciones</p></div>
<p class="foot">%s</p>
%s
<aside>Contenidos 23 y 25 de la hoja. El carrusel con la galería de la inauguración fue la pieza de Instagram con más visualizaciones y más alcance de toda la alianza. Los reels de extorsión y de Bancoldex, que antes se contaban en este bloque, hoy están en el informe general.</aside>''' % (kick('04 · CUBRIMIENTO CISE · INSTAGRAM'), SRC, BRAND))


def bar(label, w, color, val):
    return '<div class="split" style="align-items:center; gap:24px"><p style="width:340px; font-size:28px; color:#5A6270">%s</p><div style="width:1000px; height:56px; background:#F2F3F5; border-radius:10px"><div style="width:%dpx; height:56px; background:%s; border-radius:10px"></div></div><p style="font-size:30px; font-weight:700">%s</p></div>' % (label, w, color, val)


S['comparativo'] = sec('comparativo', '''%s
<h2>Dónde se vio <span class="r">más</span>.</h2>
<div class="col" style="gap:28px">
<p class="v" style="font-size:34px; font-weight:700">Informe general</p>
%s
%s
<p class="v" style="font-size:34px; font-weight:700; margin-top:16px">Cubrimiento especial CISE</p>
%s
%s
</div>
<p class="note">Las dos cifras no son equivalentes: en la web son visitas; en Instagram, visualizaciones de reels y publicaciones.</p>
<p class="foot">%s</p>
%s
<aside>Las barras de los dos bloques van a la misma escala: la de 120.113 visualizaciones de Instagram del informe general es la mayor. El informe general tiene 37 contenidos y el cubrimiento CISE 6, así que los bloques no son del mismo tamaño. Comparar visitas con visualizaciones de video da una idea de dónde estuvo la audiencia, no una equivalencia entre unidades.</aside>''' % (
    kick('05 · LECTURA CONJUNTA'),
    bar('Web · visitas', 170, '#14161A', '20.411'),
    bar('Instagram · visualizaciones', 1000, '#C8102E', '120.113'),
    bar('Web · visitas', 6, '#14161A', '666'),
    bar('Instagram · visualizaciones', 350, '#C8102E', '42.035'),
    FOOT, BRAND))

S['aprendizajes'] = sec('aprendizajes', '''%s
<h2>Lo que <span class="r">funcionó</span>.</h2>
<div class="cards">
<div class="card"><p class="num">SERVICIO PRÁCTICO</p><p class="v">‘Mi barrio en datos’ fue el artículo más leído de la alianza (1.719 visitas) y también tuvo reel: 14.250 visualizaciones.</p></div>
<div class="card"><p class="num">INAUGURACIÓN DEL CISE</p><p class="v">El carrusel de la galería fue la pieza con más alcance de toda la alianza: 27.963 visualizaciones y 16.389 cuentas alcanzadas.</p></div>
</div>
<div class="cards">
<div class="card"><p class="num">EMPRENDIMIENTO</p><p class="v">El reel de Yudis Valdez con Morezion fue la pieza con más interacciones: 592, con 13.634 visualizaciones.</p></div>
<div class="card"><p class="num">SEGURIDAD PARA COMERCIANTES</p><p class="v">La nota sobre extorsión telefónica fue la segunda más leída de la alianza: 1.494 visitas.</p></div>
</div>
<p class="foot">%s</p>
%s
<aside>Los cuatro hallazgos salen de las cifras de la hoja. Son observaciones sobre estas piezas; no hay una línea base anterior de la alianza para decir si los resultados son altos o bajos.</aside>''' % (kick('05 · APRENDIZAJES'), FOOT, BRAND))

S['cierre'] = sec('cierre', '''<div class="top">
<div class="logobox" style="position:absolute; left:0; top:0; width:140px; height:140px"><img src="%s" alt="Logo de la Cámara de Comercio de Cartagena" style="width:140px; height:140px; object-fit:contain"></div>
<div class="logobox" style="position:absolute; right:0; top:0; width:348px; height:140px; display:flex; align-items:center; justify-content:center"><img src="%s" alt="El Universal" style="width:300px; height:32px"></div>
</div>
<div style="flex:1"></div>
<h1 style="font-size:96px">Una alianza para contar el progreso que se construye en Bolívar.</h1>
<p class="sub">Cámara de Comercio de Cartagena × El Universal · Diciembre 2026</p>
<aside>Cierre del informe. El título es el de la nota que presentó la alianza el 11 de mayo de 2026.</aside>''' % (CAM, EU), 'red')


def rows(items):
    return ''.join('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>\n' % i for i in items)


TH = '<tr><th style="width:10%"></th><th style="width:52%">Artículo</th><th style="width:19%">Visitas</th><th style="width:19%">Usuarios</th></tr>'
TH = TH.replace('<th style="width:10%"></th>', '<th style="width:10%">N.º</th>')
A1 = [('1', 'Editorial: Tejiendo progreso', '98', '66'), ('2', 'Alianza para contar el progreso', '220', '168'), ('4', 'Bongueros de Soplaviento', '939', '798'), ('5', 'Economía circular, María La Baja', '238', '214'), ('6', '628 mipymes turísticas', '125', '91'), ('7', 'Mediación escolar', '378', '296'), ('8', 'Marketing gastronómico', '874', '701'), ('9', 'Lanzamiento de ANFE', '1.028', '855')]
A2 = [('10', 'Expocaribe 2026', '1.007', '810'), ('14', 'Cómo exportar desde Bolívar', '597', '428'), ('15', 'Diagnóstico Único Empresarial', '162', '129'), ('16', 'Mi barrio en datos', '1.719', '1.178'), ('17', 'Asociaciones Circulares', '299', '242'), ('18', 'Crédito ‘Mi Empresa Avanza’', '1.422', '997'), ('19', 'IXEL Moda y Sistema Moda', '1.327', '1.124')]
S['anexo-general'] = sec('anexo-general', '''%s
<h2>Artículos <span class="r">1 a 19</span>.</h2>
<div class="split" style="gap:32px">
<table class="tbl sm" style="width:816px">
%s%s</table>
<table class="tbl sm" style="width:816px">
%s%s</table>
</div>
<p class="foot">N.º de la hoja de la alianza · 15 artículos del informe general</p>
%s
<aside>Las visitas de estos 15 artículos suman 10.433. Los usuarios únicos no se suman entre artículos.</aside>''' % (kick('ANEXO A · INFORME GENERAL · WEB'), TH, rows(A1), TH, rows(A2), BRAND), 'alt')

B0 = [('28', 'Justicia en Movimiento', '684', '646'), ('29', 'Extorsión telefónica', '1.494', '1.186'), ('30', 'Conciliación en Soplaviento', '417', '351'), ('32', 'Directorio artístico y cultural', '526', '427'), ('33', 'Hub Caribe Competitivo', '690', '560'), ('34', '9 empresas buscan en China', '1.421', '1.164'), ('35', 'Cámara de Comercio, 111 años', '882', '765'), ('37', 'Foro de Jóvenes Emprendedores', '376', '320'), ('38', '322 negocios, Calamar y Zona Río', '662', '566'), ('39', 'Innova Latam 2026', '781', '688')]
B = B0 + [('40', 'Empresas buscan negocios en Miami', '1.313', '1.016'), ('41', 'Formalización en El Pozón', '361', '301'), ('42', 'Morezion: joyas y reinas', '371', '272')]
TH2 = TH.replace('width:10%', 'width:8%').replace('width:52%', 'width:56%').replace('width:19%', 'width:18%')
S['anexo-general-b'] = sec('anexo-general-b', '''%s
<h2>Artículos <span class="r">28 a 42</span>.</h2>
<table class="tbl sm" style="width:1664px">
%s%s</table>
<p class="foot">N.º de la hoja de la alianza · 13 artículos del informe general</p>
%s
<aside>Las visitas de estos 13 artículos suman 9.978. Los usuarios únicos no se suman entre artículos. Los contenidos 31, 36 y 43 son reels y están en el anexo C.</aside>''' % (kick('ANEXO B · INFORME GENERAL · WEB'), TH2, rows(B), BRAND), 'alt')

IG = [('03', 'Lanzamiento de la alianza', '23.032', '13.811', '451'), ('11', 'Inauguración Expocaribe', '9.180', '7.148', '157'), ('12', 'Emprendedor - Empresario', '8.914', '7.184', '234'), ('13', 'Asociaciones circulares', '21.255', '12.624', '505'), ('20', 'Jornada e-commerce', '7.076', '5.628', '128'), ('21', 'Mi barrio en datos', '14.250', '7.968', '393'), ('31', 'Reel Extorsión', '12.003', '7.298', '226'), ('36', 'Reel Bancoldex', '10.769', '8.303', '264'), ('43', 'Yudis Valdez y Morezion', '13.634', '10.403', '592'), ('23', 'Drone EU: llegar al CISE', '14.072', '7.984', '151'), ('25', 'Galería de la inauguración', '27.963', '16.389', '367')]
igrows = ''.join('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>\n' % i for i in IG)
S['anexo-ig'] = sec('anexo-ig', '''%s
<h2>Las 11 <span class="r">piezas</span>.</h2>
<table class="tbl sm" style="width:1664px">
<tr><th style="width:8%%">N.º</th><th style="width:36%%">Pieza</th><th style="width:16%%">Visualizaciones</th><th style="width:20%%">Alcance</th><th style="width:20%%">Interacciones</th></tr>
%s</table>
<p class="foot">N.º de la hoja · las primeras 9 son del informe general; 23 y 25, del cubrimiento CISE</p>
%s
<aside>Datos de la hoja de la alianza. El alcance no se suma entre piezas. Las visualizaciones suman 162.148: 120.113 del informe general y 42.035 del cubrimiento CISE. Las interacciones suman 3.468.</aside>''' % (kick('ANEXO C · INSTAGRAM'), igrows, BRAND), 'alt')

for k, v in S.items():
    open('project/slides/' + k + '.html', 'w', encoding='utf8').write(v)

# galería: blobs del artefacto nuevo
g = open('project/slides/galeria.html', encoding='utf8').read()
for a, b in [('ad07436b88a560af55af44190155e7f3', 'bf1db6e08976754039e3c60d52625c8d'), ('c5aa4a58bddf422d5caebfcd8945b168', '78ffc072de19bf1f4cb4865a2b3caeb1'), ('f990e3fdc75cfd5d806cb5c10f79fdef', '985981800bd58d09e72b32475468710e'), ('4277810d5d720be4fc4a52195e17a399', 'f0b804709ffb99e2ac961ec24ff9d504'), ('496d59209c1cbe568a41e69d6d684f46', 'c2450bd86e7a13d680a01af5acc933f7'), ('7c4d035efff0a2bec465e06ffcdad86c', '6578d61dc7f1c4d881b1eab6b8134d1d')]:
    g = g.replace(a, b)
open('project/slides/galeria.html', 'w', encoding='utf8').write(g)

order = ["cover", "ficha", "resultados", "web-general", "ig-general", "cise", "cise-web", "impreso", "galeria", "ig-cise", "comparativo", "aprendizajes", "cierre", "anexo-general", "anexo-general-b", "anexo-ig"]
deck = {"v": 5, "createdOnFiles": {"v": 1, "at": "2026-12-16T20:58:00Z"}, "lists": "css", "format": {"v": 1, "shared": ["project/deck.css"]}, "title": "Informe alianza Cámara de Comercio y El Universal (actualizado)", "order": order,
        "sections": {"s1": {"description": "Qué es la alianza y qué sumó en total", "start": "cover"}, "s2": {"description": "Resultados del informe general en la web y en Instagram", "start": "web-general"}, "s3": {"description": "Cubrimiento especial apertura CISE Santa Rosa (6 contenidos): web, página impresa, fotos e Instagram", "start": "cise"}, "s4": {"description": "Lectura conjunta de los resultados", "start": "comparativo"}, "s5": {"description": "Anexos con todas las cifras", "start": "anexo-general"}},
        "faces": {"inter": {"family": "Inter", "href": "https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap"}}, "designSystems": []}
json.dump(deck, open('project/deck.json', 'w', encoding='utf8'), ensure_ascii=False)
print('ok', len(S) + 1)
