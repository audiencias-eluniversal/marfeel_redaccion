D = r'D:\workspaces\marfeel_redaccion\salida\puntuales\2026-12-15_DEFENSORIA_DEL_PUEBLO_34277\_deck\project\slides'
EU = '/_blob/5f03bbd8ba9003f7352001b7e350b8a5'
SITIO = '/_blob/cd66894c45ea7a07fdc98fec9c3b48b9'
URL = 'https://www.eluniversal.com.co/colombia/2026/12/11/trafico-de-fauna-en-colombia-mas-de-164-mil-animales-silvestres-afectados-en-cuatro-anos/'
TITULAR = 'Tráfico de fauna en Colombia: más de 164 mil animales silvestres afectados en cuatro años'

open(D + r'\nota.html', 'w', encoding='utf8').write('''<section id="nota" data-transition="fade">
<div class="split" style="gap:64px">
<div class="col" style="width:928px; gap:32px">
<div class="kickrow"><div class="dot"></div><p class="kick">02 · LA NOTA</p></div>
<h2>La <span class="r">nota</span> en el sitio.</h2>
<div class="card" style="flex:none"><p class="k">Publicada el 11 de diciembre de 2026</p><p class="v">''' + TITULAR + '''</p><p class="t" style="font-size:22px; word-break:break-all"><a href="''' + URL + '''">''' + URL + '''</a></p></div>
<div class="cards">
<div class="card"><p class="big r">153</p><p class="lab">vistas de la nota</p></div>
<div class="card"><p class="big r">133</p><p class="lab">usuarios únicos</p></div>
</div>
</div>
<div class="monitor" style="width:672px">
<div class="bezel"><img class="shot" src="''' + SITIO + '''" alt="Captura de la nota sobre tráfico de fauna en eluniversal.com.co"></div>
<div class="neck"></div>
<div class="base"></div>
</div>
</div>
<p class="foot">Datos de Marfeel · del 11 al 15 de diciembre de 2026 (día en curso) · Captura del 15 de diciembre de 2026</p>
<img class="brand" src="''' + EU + '''" alt="El Universal">
<aside>Cifras de Marfeel para la URL de la nota, desde su publicación el 11 de diciembre hasta el 15 de diciembre de 2026, con el día 15 aún en curso: 153 vistas y 133 usuarios únicos (los usuarios únicos no se suman por día). Son cifras de la nota, distintas a las de cada red, y no se suman con ellas. Captura de la nota en el sitio del 15 de diciembre de 2026.</aside>
</section>
''')

open(D + r'\impactos.html', 'w', encoding='utf8').write('''<section id="impactos" data-transition="fade">
<div class="kickrow"><div class="dot"></div><p class="kick">07 · IMPACTOS TOTALES</p></div>
<h2>Los impactos, en <span class="r">un solo número</span>.</h2>
<div class="cards" style="flex:1">
<div class="card" style="background:#C8102E; justify-content:center; align-items:flex-start"><p class="big" style="font-size:260px; color:#FCFCFD">31.123</p><p class="lab" style="font-size:44px; color:#FCFCFD">impactos en total</p></div>
</div>
<p class="foot">Native ads, publicaciones en Facebook y X, historia en Instagram y nota · Defensoría del Pueblo × El Universal</p>
<img class="brand" src="''' + EU + '''" alt="El Universal">
<aside>Impactos totales: 31.123 = 25.092 impresiones de native ads + 3.969 visualizaciones de la publicación de Facebook + 1.437 visualizaciones de la historia de Instagram + 472 visualizaciones de la publicación de X + 153 vistas de la nota (Marfeel, del 11 al 15 de diciembre de 2026, día en curso). Se suman impresiones, visualizaciones y vistas por indicación; no se incluyen espectadores ni usuarios únicos.</aside>
</section>
''')
