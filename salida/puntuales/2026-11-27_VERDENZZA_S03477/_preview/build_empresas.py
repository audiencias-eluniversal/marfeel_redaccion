import json, os, shutil
live = r'C:\Users\VBETAN~1\AppData\Local\Temp\claude\2c80cf90f0d45602\7e0b9d48-25fb-42eb-ad66-f4051bd5c403\scratchpad\artifact-files\5cb210f4-0f86-4319-9297-47ca469d3dd5\project\deck.json'
os.chdir(r'D:\workspaces\marfeel_redaccion\salida\puntuales\2026-11-27_VERDENZZA_S03477\_deck\project')
EU = '/_blob/d1c774ab617119b7b78109873bf4b49a'
URL = 'https://www.eluniversal.com.co/informe-empresarial/2026/10/26/busca-vivienda-en-la-zona-norte-de-cartagena-verdenzza-esta-por-cerrar-su-primera-etapa/'

d = json.load(open(live, encoding='utf8'))
if 'empresas-comunican' not in d['order']:
    i = d['order'].index('resultados-banners') + 1
    d['order'].insert(i, 'empresas-comunican')
d['sections']['s4'] = {"description": "Empresas Comunican: la nota de Verdenzza", "start": "empresas-comunican"}
json.dump(d, open('deck.json', 'w', encoding='utf8'), ensure_ascii=False)

html = '''<section id="empresas-comunican" data-transition="fade">
<div class="kickrow"><div class="dot"></div><p class="kick">06 · EMPRESAS COMUNICAN</p></div>
<h2><span class="r">Empresas Comunican</span>: la nota de Verdenzza.</h2>
<div class="card" style="flex:none"><p class="k">Informe Empresarial · 26 de octubre de 2026</p><p class="v"><a href="''' + URL + '''">¿Busca vivienda en la Zona Norte de Cartagena? Verdenzza está por cerrar su primera etapa</a></p></div>
<div class="cards">
<div class="card"><p class="big r">783</p><p class="lab">vistas de la nota</p></div>
<div class="card"><p class="big r">665</p><p class="lab">usuarios únicos</p></div>
</div>
<p class="foot">Datos de Marfeel · del 26 de octubre al 1 de diciembre de 2026 · Verdenzza × El Universal</p>
<img class="brand" src="''' + EU + '''" alt="El Universal">
<aside>Nota de Informe Empresarial publicada el 26 de octubre de 2026 a las 5:06 a. m. Cifras de Marfeel desde la publicación hasta el 1 de diciembre de 2026: 783 vistas y 665 usuarios únicos (los usuarios únicos no se suman por día). La mayor parte llegó en la primera semana (364 vistas del 26 de octubre al 1 de noviembre); hay un repunte el 30 de noviembre y el 1 de diciembre (70 y 199 vistas). Son cifras de la nota, distintas a las de redes y banners, y no se suman con ellas.</aside>
</section>
'''
open('slides/empresas-comunican.html', 'w', encoding='utf8').write(html)
print(d['order'])
