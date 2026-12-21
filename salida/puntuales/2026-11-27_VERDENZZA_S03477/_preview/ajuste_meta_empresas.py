import os, json
os.chdir(r'D:\workspaces\marfeel_redaccion\salida\puntuales\2026-11-27_VERDENZZA_S03477\_deck\project\slides')
NOTA = '/_blob/f831fd77f73c3ed5ee471eccc46e679c'
EU = '/_blob/d1c774ab617119b7b78109873bf4b49a'
URL = 'https://www.eluniversal.com.co/informe-empresarial/2026/10/26/busca-vivienda-en-la-zona-norte-de-cartagena-verdenzza-esta-por-cerrar-su-primera-etapa/'


def rep(f, a, b):
    s = open(f, encoding='utf8').read()
    assert a in s, (f, a)
    open(f, 'w', encoding='utf8').write(s.replace(a, b))


# slide 3: capturas de Ads Manager de Meta
rep('redes.html', '02 · LAS PIEZAS', '02 · CAMPAÑA EN META')
rep('redes.html', '<h2> <span class="r">Capturas</span> en el celular.</h2>',
    '<h2><span class="r">Capturas</span> de Ads Manager de Meta.</h2>')
rep('redes.html', 'Anuncios publicados con El Universal como página, con el botón Reservar hacia el proyecto.',
    'Los anuncios de la campaña en Meta, con los que se generaron las impresiones.')
rep('redes.html', 'Capturas de la campaña · Octubre de 2026', 'Capturas de Ads Manager de Meta · Octubre de 2026')
s = open('redes.html', encoding='utf8').read()
a = s.index('<aside>')
s = s[:a] + '<aside>Capturas de la campaña en Ads Manager de Meta: los dos anuncios que generaron las impresiones que se muestran en la siguiente slide. Ambos con el mensaje «Imagina tu futuro en Verdenzza», el 80% de la primera etapa vendido y el botón Reservar.</aside>\n</section>\n'
open('redes.html', 'w', encoding='utf8').write(s)

# slide 4: resultados de la campaña en Meta
rep('resultados.html', '03 · RESULTADOS EN REDES SOCIALES', '03 · RESULTADOS DE LA CAMPAÑA EN META')
rep('resultados.html', 'En redes sociales se sumaron', 'En Meta se sumaron')
rep('resultados.html', 'impresiones en redes sociales', 'impresiones en Meta')
rep('resultados.html', 'Resultados de la campaña en redes (no incluyen los banners)', 'Resultados de la campaña en Meta, de Ads Manager (no incluyen los banners)')

# slide 8: Empresas Comunican con mockup de escritorio
html = '''<section id="empresas-comunican" data-transition="fade">
<div class="split" style="gap:64px">
<div class="col" style="width:928px; gap:32px">
<div class="kickrow"><div class="dot"></div><p class="kick">06 · EMPRESAS COMUNICAN</p></div>
<h2>Empresas <span class="r">Comunican</span>.</h2>
<div class="card" style="flex:none"><p class="k">Informe Empresarial · 26 de octubre de 2026</p><p class="v"><a href="''' + URL + '''">¿Busca vivienda en la Zona Norte de Cartagena? Verdenzza está por cerrar su primera etapa</a></p></div>
<div class="cards">
<div class="card"><p class="big r">783</p><p class="lab">vistas de la nota</p></div>
<div class="card"><p class="big r">665</p><p class="lab">usuarios únicos</p></div>
</div>
</div>
<div class="monitor" style="width:672px">
<div class="bezel"><img class="shot" src="''' + NOTA + '''" alt="Captura de la nota de Empresas Comunican sobre Verdenzza en eluniversal.com.co"></div>
<div class="neck"></div>
<div class="base"></div>
</div>
</div>
<p class="foot">Datos de Marfeel · del 26 de octubre al 1 de diciembre de 2026 · Captura del 2 de diciembre de 2026</p>
<img class="brand" src="''' + EU + '''" alt="El Universal">
<aside>Nota de Informe Empresarial publicada el 26 de octubre de 2026 a las 5:06 a. m., tal como se ve en el sitio (captura del 2 de diciembre de 2026). Cifras de Marfeel desde la publicación hasta el 1 de diciembre de 2026: 783 vistas y 665 usuarios únicos (los usuarios únicos no se suman por día). Son cifras de la nota, distintas a las de Meta y banners, y no se suman con ellas.</aside>
</section>
'''
open('empresas-comunican.html', 'w', encoding='utf8').write(html)
print('ok')
