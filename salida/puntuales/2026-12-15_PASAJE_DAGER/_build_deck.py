import csv, json, os, shutil
P = r'D:\workspaces\marfeel_redaccion\salida\puntuales\2026-12-15_PASAJE_DAGER'
os.makedirs(P + r'\_deck\project\slides', exist_ok=True)
shutil.copy(r'D:\workspaces\marfeel_redaccion\salida\puntuales\2026-12-15_DEFENSORIA_DEL_PUEBLO_34277\_deck\project\deck.css', P + r'\_deck\project\deck.css')
os.chdir(P + r'\_deck\project')
EU = '/_blob/7221bfa1f173de915da9bbd2b2092d77'
EUW = '/_blob/0a91b9531d16e2e9b73530a63bf7da41'
SHOTS = {'nota1': '/_blob/54e8b64d7490ca3b4420a82ecf27e040', 'nota2': '/_blob/65af7b868c82a5601d0f29fe92cae1b0', 'nota3': '/_blob/a8a1058ae133d7002788b067a322fd4b', 'nota4': '/_blob/2842d5ec022e6a3f0f18b3e15acc2398'}

NOTAS = [
    dict(id='nota1', carpeta='nota1_2026-10-25', ini='25 de octubre',
         titulo='Historia del pasaje Dáger: una joya republicana del Centro Histórico de Cartagena',
         url='https://www.eluniversal.com.co/cartagena/2026/10/25/historia-del-pasaje-dager-una-joya-republicana-del-centro-historico-de-cartagena/'),
    dict(id='nota2', carpeta='nota2_2026-10-29', ini='29 de octubre',
         titulo='Pasaje Dáger, la nueva joya comercial del Centro Histórico de Cartagena',
         url='https://www.eluniversal.com.co/informe-empresarial/2026/10/29/pasaje-dager-la-nueva-joya-comercial-del-centro-historico-de-cartagena/'),
    dict(id='nota3', carpeta='nota3_2026-11-05', ini='5 de noviembre',
         titulo='Pasaje Dáger: el nuevo hito gastronómico de Cartagena',
         url='https://www.eluniversal.com.co/cartagena/2026/11/05/pasaje-dager-el-nuevo-hito-gastronomico-de-cartagena/'),
    dict(id='nota4', carpeta='nota4_2026-12-09', ini='9 de diciembre',
         titulo='La arquitectura republicana vuelve a abrir sus puertas en Cartagena',
         url='https://www.eluniversal.com.co/informe-empresarial/2026/12/09/la-arquitectura-republicana-vuelve-a-abrir-sus-puertas-en-cartagena/'),
]


def fm(n):
    return f'{int(n):,}'.replace(',', '.')


for n in NOTAS:
    ruta = P + r'\marfeel' + '\\' + n['carpeta'] + r'\marfeel_totales.csv'
    with open(ruta, encoding='utf-8-sig') as f:
        filas = list(csv.reader(f))
    cab = filas[0]
    tot = [r for r in filas if r[0] == 'TOTAL'][0]
    n['vistas'] = int(float(tot[cab.index('pageViewsTotal')]))
    n['usuarios'] = int(float(tot[cab.index('uniqueUsers')]))
    print(n['id'], n['vistas'], n['usuarios'])

deck = {"v": 5, "createdOnFiles": {"v": 1, "at": "2026-12-15T21:40:58Z"}, "lists": "css",
        "format": {"v": 1, "shared": ["project/deck.css"]}, "title": "Informe Pasaje Dáger",
        "order": ["cover", "ficha", "nota1", "nota2", "nota3", "nota4", "cierre"],
        "sections": {"s1": {"description": "Qué se difundió", "start": "cover"},
                     "s2": {"description": "Las cuatro notas, una por una", "start": "nota1"}},
        "faces": {"inter": {"family": "Inter", "href": "https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap"},
                  "cormorant-garamond": {"family": "Cormorant Garamond", "href": "https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&display=swap"}},
        "designSystems": []}
json.dump(deck, open('deck.json', 'w', encoding='utf8'), ensure_ascii=False)
for f in os.listdir('slides'):
    os.remove('slides/' + f)

# Texto como logo (del proyecto pasaje-dager-mailerlite): PASAJE DÁGER + CENTRO HISTÓRICO · CARTAGENA
def wordmark(color, color2, w=760):
    return ('<div style="position:absolute; left:0; top:20px; width:' + str(w) + 'px">'
            '<p style="font-family:\'Cormorant Garamond\', Georgia, serif; font-weight:700; font-size:64px; letter-spacing:0.12em; line-height:1; color:' + color + '">PASAJE DÁGER</p>'
            '<p style="font-size:24px; letter-spacing:0.24em; line-height:1; color:' + color2 + '; margin-top:14px">CENTRO HISTÓRICO · CARTAGENA</p></div>')


def top(wm, eu):
    return ('<div class="top">\n' + wm + '\n<img src="' + eu +
            '" alt="El Universal" style="position:absolute; right:0; top:50px; width:373px; height:40px">\n</div>')


S = {}
S['cover'] = '<section id="cover" data-transition="fade">\n' + top(wordmark('#A65A42', '#5E554B'), EU) + '''
<div style="flex:1"></div>
<div class="rule" style="background:#A65A42"></div>
<div class="kickrow"><div class="dot" style="background:#A65A42"></div><p class="kick" style="color:#A65A42">INFORME PUNTUAL · CONTENIDOS DIGITALES</p></div>
<h1>Pasaje Dáger en <span class="r">eluniversal.com.co</span>.</h1>
<p class="sub">Cuatro notas · Pasaje Dáger × El Universal</p>
<aside>Informe puntual de los contenidos digitales de Pasaje Dáger publicados en eluniversal.com.co: cuatro notas, presentadas una por una.</aside>
</section>
'''
S['ficha'] = '''<section id="ficha" data-transition="fade">
<div class="kickrow"><div class="dot"></div><p class="kick">01 · FICHA</p></div>
<h2>Qué se <span class="r">publicó</span>.</h2>
<div class="cards">
<div class="card"><p class="k">Anunciante</p><p class="v">Pasaje Dáger</p></div>
<div class="card"><p class="k">Formato</p><p class="v">Contenidos digitales</p></div>
<div class="card"><p class="k">Notas</p><p class="v">4 notas en eluniversal.com.co</p></div>
</div>
<div class="cards">
<div class="card"><p class="k">Publicadas</p><p class="v">Del 25 de octubre al 9 de diciembre de 2026</p></div>
<div class="card"><p class="k">Medición</p><p class="v">Vistas y usuarios únicos de cada nota, según Marfeel</p></div>
</div>
<p class="foot">Pasaje Dáger × El Universal</p>
<img class="brand" src="''' + EU + '''" alt="El Universal">
<aside>Datos del informe. Las cuatro notas se presentan una por una. Las fechas son las de la URL de cada nota.</aside>
</section>
'''
for i, n in enumerate(NOTAS, 1):
    S[n['id']] = ('<section id="' + n['id'] + '" data-transition="fade">\n'
        '<div class="split" style="gap:64px">\n<div class="col" style="width:928px; gap:32px">\n'
        '<div class="kickrow"><div class="dot"></div><p class="kick">0' + str(i + 1) + ' · NOTA ' + str(i) + ' DE 4</p></div>\n'
        '<h2 style="font-size:56px">' + n['titulo'] + '</h2>\n'
        '<div class="card" style="flex:none"><p class="k">Nota publicada en eluniversal.com.co</p>'
        '<p class="t" style="font-size:22px; word-break:break-all"><a href="' + n['url'] + '">' + n['url'] + '</a></p></div>\n'
        '<div class="cards">\n'
        '<div class="card"><p class="big r">' + fm(n['vistas']) + '</p><p class="lab">vistas de la nota</p></div>\n'
        '<div class="card"><p class="big r">' + fm(n['usuarios']) + '</p><p class="lab">usuarios únicos</p></div>\n'
        '</div>\n</div>\n'
        '<div class="monitor" style="width:672px">\n<div class="bezel"><img class="shot" src="' + SHOTS[n['id']] + '" alt="Captura de la nota ' + n['titulo'] + ' en eluniversal.com.co" style="height:400px"></div>\n<div class="neck"></div>\n<div class="base"></div>\n</div>\n</div>\n'
        '<p class="foot">Datos de Marfeel · del ' + n['ini'] + ' al 15 de diciembre de 2026 (día en curso) · Captura del 15 de diciembre de 2026</p>\n'
        '<img class="brand" src="' + EU + '" alt="El Universal">\n'
        '<aside>Cifras de Marfeel para la URL de la nota, desde el ' + n['ini'] + ' hasta el 15 de diciembre de 2026, con el día 15 aún en curso: ' + fm(n['vistas']) + ' vistas y ' + fm(n['usuarios']) + ' usuarios únicos. Son cifras de esta nota y no se suman con las de las otras. Captura de la nota en el sitio del 15 de diciembre de 2026.</aside>\n</section>\n')
S['cierre'] = '<section id="cierre" class="red" data-transition="fade">\n' + top(wordmark('#FCFCFD', '#FCFCFD'), EUW) + '''
<div style="flex:1"></div>
<h1 style="font-size:112px">La arquitectura republicana vuelve a abrir sus puertas en Cartagena.</h1>
<p class="sub">Pasaje Dáger × El Universal</p>
<aside>Cierre del informe. La frase es el titular de la cuarta nota.</aside>
</section>
'''
for k, v in S.items():
    open('slides/' + k + '.html', 'w', encoding='utf8').write(v)
print('ok', list(S))
