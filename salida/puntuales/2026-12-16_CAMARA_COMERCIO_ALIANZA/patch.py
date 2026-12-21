import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
s = open('gen.py', encoding='utf8').read()

# comprobación de sumas con los datos de la hoja
web_gen = [98,220,939,238,125,378,874,1028,1007,597,162,1719,299,255,1327,684,1494,417,526,690,1421,882,376,662,780,1313,361,371]
web_cise = [465, 201]
ig_gen = [(18199,424),(9180,157),(8914,234),(15779,481),(7076,128),(11351,379),(9526,217),(10769,264),(13633,592)]
ig_cise = [(9992,142),(27963,367)]
print(len(web_gen), sum(web_gen), sum(web_cise), sum(web_gen)+sum(web_cise))
print(len(ig_gen), sum(a for a, b in ig_gen), sum(b for a, b in ig_gen), sum(a for a, b in ig_cise), sum(b for a, b in ig_cise))
print(sum(a for a, b in ig_gen + ig_cise), sum(b for a, b in ig_gen + ig_cise))
print(sum([684,1494,417,526,690,1421,882,376,662,780,1313,361,371]))


def rep(a, b, count=1):
    global s
    assert s.count(a) >= 1, a
    s = s.replace(a, b)


# portada
rep('Artículos del 10 de mayo al 6 de noviembre de 2026', 'Artículos del 10 de mayo al 11 de diciembre de 2026')
rep('Reúne 39 contenidos: 27 artículos en eluniversal.com.co, 10 piezas en Instagram', 'Reúne 43 contenidos: 30 artículos en eluniversal.com.co, 11 piezas en Instagram')
# ficha
rep('10 de mayo al 6 de noviembre de 2026</p>', '10 de mayo al 11 de diciembre de 2026</p>')
rep('39 en total, en dos bloques: informe general (33) y cubrimiento del CISE Santa Rosa (6)', '43 en total, en dos bloques: informe general (37) y cubrimiento del CISE Santa Rosa (6)')
rep('27 artículos en eluniversal.com.co</p>', '30 artículos en eluniversal.com.co</p>')
rep('10 piezas entre reels y una publicación', '11 piezas entre reels y una publicación')
rep('Los 39 contenidos son los de la hoja de la alianza.', 'Los 43 contenidos son los de la hoja de la alianza.')
rep('Los contenidos 28 a 39 quedaron fuera de ese bloque', 'Los contenidos 28 a 43 quedaron fuera de ese bloque')
# resultados
rep('<span class="r">17.864</span> visitas en la web y <span class="r">128.749</span> visualizaciones', '<span class="r">19.909</span> visitas en la web y <span class="r">142.382</span> visualizaciones')
rep('<p class="big r">27</p><p class="lab">artículos publicados', '<p class="big r">30</p><p class="lab">artículos publicados')
rep('<p class="big">17.864</p>', '<p class="big">19.909</p>')
rep('<p class="big r">128.749</p><p class="lab">visualizaciones en Instagram, en 10 piezas', '<p class="big r">142.382</p><p class="lab">visualizaciones en Instagram, en 11 piezas')
rep('<p class="big">2.793</p><p class="lab">interacciones en esas 10 piezas', '<p class="big">3.385</p><p class="lab">interacciones en esas 11 piezas')
rep('suma de los 27 artículos (17.198 del informe general y 666 del cubrimiento CISE). Visualizaciones: suma de las 10 piezas de Instagram (90.794 del informe general y 37.955 del cubrimiento CISE). Interacciones: 2.284 del informe general y 509 del cubrimiento CISE.', 'suma de los 30 artículos (19.243 del informe general y 666 del cubrimiento CISE). Visualizaciones: suma de las 11 piezas de Instagram (104.427 del informe general y 37.955 del cubrimiento CISE). Interacciones: 2.876 del informe general y 509 del cubrimiento CISE.')
# web general
rep('25 artículos sumaron <span class="r">17.198</span>', '28 artículos sumaron <span class="r">19.243</span>')
rep('<p class="big r">17.198</p><p class="lab">visitas</p>', '<p class="big r">19.243</p><p class="lab">visitas</p>')
rep('<p class="big">25</p><p class="lab">artículos del informe general', '<p class="big">28</p><p class="lab">artículos del informe general')
rep('<tr><td>ANFE, academia para el talento</td><td>1.028</td><td>855</td></tr>', '<tr><td>Empresas buscan negocios en Miami</td><td>1.313</td><td>1.016</td></tr>')
rep('los contenidos 1 a 19 y 28 a 39 que son artículos web (15 y 10). Las visitas suman 17.198 (9.266 y 7.932). Los usuarios únicos no se suman entre artículos. El detalle de los 25 artículos está en los anexos A y B.', 'los contenidos 1 a 19 y 28 a 42 que son artículos web (15 y 13). Las visitas suman 19.243 (9.266 y 9.977). Los usuarios únicos no se suman entre artículos. El detalle de los 28 artículos está en los anexos A y B.')
# ig general
rep('<h2>8 piezas, <span class="r">90.794</span>', '<h2>9 piezas, <span class="r">104.427</span>')
rep('<p class="num">21 · REEL</p><h3>Mi barrio en datos</h3><p class="big">11.351</p><p class="t">visualizaciones · 7.887 de alcance</p>', '<p class="num">43 · REEL</p><h3>Yudis Valdez y Morezion</h3><p class="big">13.633</p><p class="t">visualizaciones · 10.312 de alcance</p>')
rep('Las 8 piezas del informe general juntas</p><p class="v">90.794 visualizaciones · 2.284 interacciones', 'Las 9 piezas del informe general juntas</p><p class="v">104.427 visualizaciones · 2.876 interacciones')
rep('Las ocho piezas son el lanzamiento de la alianza, la inauguración de Expocaribe, el reel de emprendedor y empresario, asociaciones circulares, jornada e-commerce, Mi barrio en datos, el reel de extorsión y el de Bancoldex.', 'Las nueve piezas son el lanzamiento de la alianza, la inauguración de Expocaribe, el reel de emprendedor y empresario, asociaciones circulares, jornada e-commerce, Mi barrio en datos, el reel de extorsión, el de Bancoldex y el de Yudis Valdez con Morezion.')
# cise web
rep('hoy están en el informe general son los contenidos 28 a 39', 'hoy están en el informe general son los contenidos 28 a 43')
# comparativo
rep("bar('Web · visitas', 190, '#14161A', '17.198')", "bar('Web · visitas', 184, '#14161A', '19.243')")
rep("bar('Instagram · visualizaciones', 1000, '#C8102E', '90.794')", "bar('Instagram · visualizaciones', 1000, '#C8102E', '104.427')")
rep("bar('Web · visitas', 8, '#14161A', '666')", "bar('Web · visitas', 6, '#14161A', '666')")
rep("bar('Instagram · visualizaciones', 418, '#C8102E', '37.955')", "bar('Instagram · visualizaciones', 363, '#C8102E', '37.955')")
rep('la de 90.794 visualizaciones de Instagram del informe general es la mayor. El informe general tiene 33 contenidos', 'la de 104.427 visualizaciones de Instagram del informe general es la mayor. El informe general tiene 37 contenidos')
# aprendizajes
rep('<div class="card"><p class="num">ECONOMÍA CIRCULAR</p><p class="v">‘Asociaciones circulares’ fue la pieza con más interacciones: 481, con 15.779 visualizaciones.</p></div>', '<div class="card"><p class="num">EMPRENDIMIENTO</p><p class="v">El reel de Yudis Valdez con Morezion fue la pieza con más interacciones: 592, con 13.633 visualizaciones.</p></div>')
# anexo B
rep("B = [", "B0 = [")
rep("TH2 = TH.replace", "B = B0 + [('40', 'Empresas buscan negocios en Miami', '1.313', '1.016'), ('41', 'Formalización en El Pozón', '361', '301'), ('42', 'Morezion: joyas y reinas', '371', '272')]\nTH2 = TH.replace")
rep('<h2>Artículos <span class="r">28 a 39</span>.</h2>', '<h2>Artículos <span class="r">28 a 42</span>.</h2>')
rep('10 artículos del informe general', '13 artículos del informe general')
rep('Las visitas de estos 10 artículos suman 7.932. Los usuarios únicos no se suman entre artículos. Los contenidos 31 y 36 son reels y están en el anexo C.', 'Las visitas de estos 13 artículos suman 9.977. Los usuarios únicos no se suman entre artículos. Los contenidos 31, 36 y 43 son reels y están en el anexo C.')
# anexo IG
rep("('36', 'Reel Bancoldex', '10.769', '8.219', '264'),", "('36', 'Reel Bancoldex', '10.769', '8.219', '264'), ('43', 'Yudis Valdez y Morezion', '13.633', '10.312', '592'),")
rep('<h2>Las 10 <span class="r">piezas</span>.</h2>', '<h2>Las 11 <span class="r">piezas</span>.</h2>')
rep('las primeras 8 son del informe general', 'las primeras 9 son del informe general')
rep('Las visualizaciones suman 128.749: 90.794 del informe general y 37.955 del cubrimiento CISE. Las interacciones suman 2.793.', 'Las visualizaciones suman 142.382: 104.427 del informe general y 37.955 del cubrimiento CISE. Las interacciones suman 3.385.')
open('gen.py', 'w', encoding='utf8').write(s)
print('patched')
