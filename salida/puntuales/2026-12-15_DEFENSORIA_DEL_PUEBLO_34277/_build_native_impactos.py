import os
D = r'D:\workspaces\marfeel_redaccion\salida\puntuales\2026-12-15_DEFENSORIA_DEL_PUEBLO_34277\_deck\project\slides'
EU = '/_blob/5f03bbd8ba9003f7352001b7e350b8a5'
NATIVE = '/_blob/c3c7599961419632b9b91f2960ab0f99'

# Cifras (las del usuario y las ya incluidas en el informe)
native, nota, fb, x, ig = 25092, 153, 3969, 472, 1437
total = native + nota + fb + x + ig
f = lambda n: f'{n:,}'.replace(',', '.')
print('total', f(total))

open(D + r'\native.html', 'w', encoding='utf8').write('''<section id="native" data-transition="fade">
<div class="split" style="gap:64px">
<div class="col" style="width:880px; gap:32px">
<div class="kickrow"><div class="dot"></div><p class="kick">03 · NATIVE ADS</p></div>
<h2><span class="r">Native ads</span> en artículos de El Universal.</h2>
<div class="cards">
<div class="card"><p class="big r">''' + f(native) + '''</p><p class="lab">impresiones</p></div>
</div>
<p class="note" style="font-size:32px">Anuncio con el titular de la nota, marcado como contenido patrocinado, dentro de los artículos del sitio.</p>
</div>
<div class="monitor" style="width:672px">
<div class="bezel"><img class="shot" src="''' + NATIVE + '''" alt="Captura de un artículo de El Universal con el native ad de la nota sobre tráfico de fauna en la columna derecha" style="height:345px"></div>
<div class="neck"></div>
<div class="base"></div>
</div>
</div>
<p class="foot" style="width:1100px">Captura del 15 de diciembre de 2026 · eluniversal.com.co</p>
<img class="brand" src="''' + EU + '''" alt="El Universal">
<aside>Native ad de la nota de la Defensoría del Pueblo dentro de artículos de El Universal, como se ve en la captura del 15 de diciembre de 2026: ''' + f(native) + ''' impresiones, cifra indicada para el informe.</aside>
</section>
''')

open(D + r'\impactos.html', 'w', encoding='utf8').write('''<section id="impactos" data-transition="fade">
<div class="kickrow"><div class="dot"></div><p class="kick">07 · IMPACTOS TOTALES</p></div>
<h2>Los impactos, en <span class="r">un solo número</span>.</h2>
<div class="cards">
<div class="card" style="background:#C8102E"><p class="big" style="font-size:150px; color:#FCFCFD">''' + f(total) + '''</p><p class="lab" style="font-size:34px; color:#FCFCFD">impactos en total, suma de las cinco cifras de abajo</p></div>
</div>
<div class="cards">
<div class="card"><p class="big r" style="font-size:56px">''' + f(native) + '''</p><p class="lab">impresiones de native ads</p></div>
<div class="card"><p class="big r" style="font-size:56px">''' + f(fb) + '''</p><p class="lab">visualizaciones en Facebook</p></div>
<div class="card"><p class="big r" style="font-size:56px">''' + f(ig) + '''</p><p class="lab">visualizaciones de la historia en Instagram</p></div>
<div class="card"><p class="big r" style="font-size:56px">''' + f(x) + '''</p><p class="lab">visualizaciones en X</p></div>
<div class="card"><p class="big r" style="font-size:56px">''' + f(nota) + '''</p><p class="lab">vistas de la nota</p></div>
</div>
<p class="foot">Suma de impresiones, visualizaciones y vistas; no incluye alcance ni espectadores · Defensoría del Pueblo × El Universal</p>
<img class="brand" src="''' + EU + '''" alt="El Universal">
<aside>Impactos totales: ''' + f(total) + ''' = ''' + f(native) + ''' impresiones de native ads + ''' + f(fb) + ''' visualizaciones de la publicación de Facebook + ''' + f(ig) + ''' visualizaciones de la historia de Instagram + ''' + f(x) + ''' visualizaciones de la publicación de X + ''' + f(nota) + ''' vistas de la nota (Marfeel, del 11 al 15 de diciembre de 2026, día en curso). Se suman impresiones, visualizaciones y vistas por indicación; no se incluyen espectadores ni usuarios únicos.</aside>
</section>
''')
