import os
BASE = r'D:\workspaces\marfeel_redaccion\salida\puntuales'


def phone(src, alt, cap, h):
    return ('<div class="monitor" style="width:328px">\n<div class="phone" style="padding:14px"><img src="' + src +
            '" alt="' + alt + '" style="width:300px; height:' + str(h) + 'px; object-fit:cover"></div>\n'
            '<p style="font-size:44px; font-weight:800; letter-spacing:-1px; margin-top:28px">' + cap + '</p>\n</div>')


def card(big, lab):
    return ('<div class="card"><p class="big r" style="font-size:80px">' + big + '</p><p class="lab">' + lab + '</p></div>')


def slide(id_, kick, h2, rows, img, alt, cap, h, foot, note, EU, alt_cls=''):
    cards = ''.join('<div class="cards">\n' + '\n'.join(card(*c) for c in r) + '\n</div>\n' for r in rows)
    return ('<section id="' + id_ + '" data-transition="fade">\n<div class="split" style="gap:64px">\n'
            '<div class="col" style="width:1100px; gap:32px">\n'
            '<div class="kickrow"><div class="dot"></div><p class="kick">' + kick + '</p></div>\n'
            '<h2>' + h2 + '</h2>\n' + cards + '</div>\n' + phone(img, alt, cap, h) + '\n</div>\n'
            '<p class="foot" style="width:1100px">' + foot + '</p>\n'
            '<img class="brand" src="' + EU + '" alt="El Universal">\n<aside>' + note + '</aside>\n</section>\n')


# Harina
EU_H = '/_blob/75f933a0fb01a1f07c83a284085037b3'
d = BASE + r'\2026-12-07_HARINA_3_CASTILLOS\_deck\project\slides'
open(d + r'\carrusel.html', 'w', encoding='utf8').write(slide(
    'carrusel', '04 · CARRUSEL EN INSTAGRAM', 'Un <span class="r">carrusel</span> en Instagram.',
    [[('1,9 mil', 'visualizaciones'), ('1,7 mil', 'espectadores')],
     [('9', 'interacciones'), ('1 h 5 min', 'tiempo de reproducción')]],
    '/_blob/11df2d52e463a25e6b0c20cdaf626508', 'Celular con el carrusel de Harina 3 Castillos en la cuenta eluniversalctg', 'Carrusel', 600,
    'Publicación del 12 de noviembre de 2026 · eluniversalctg y harina3castillos · Resumen de la publicación',
    'Carrusel de Instagram publicado el 12 de noviembre en eluniversalctg junto con harina3castillos. Resumen: 1,9 mil visualizaciones, 1,7 mil espectadores, 9 interacciones y 1 h 5 min de tiempo de reproducción, tal como se muestran en la captura.', EU_H))
open(d + r'\reel.html', 'w', encoding='utf8').write(slide(
    'reel', '05 · REEL', 'Un <span class="r">reel</span> de Harina 3 Castillos.',
    [[('46,7 mil', 'visualizaciones'), ('298', 'interacciones')],
     [('36', 'clics en el enlace')]],
    '/_blob/e95427841351d64e18fc4984fa55ac81', 'Celular con el reel de Harina 3 Castillos publicado por El Universal', 'Reel', 600,
    'Captura del reel · Resumen del reel',
    'Reel de Harina 3 Castillos publicado por El Universal. Resumen: 46,7 mil visualizaciones, 298 interacciones y 36 clics en el enlace, tal como se muestran en la captura. Cifras propias de este reel, no se suman con las del carrusel ni con las de la campaña.', EU_H))

# Expreso Brasilia
EU_E = '/_blob/b0b3d50f5fb0052f41196c8226bab39f'
d = BASE + r'\2026-12-07_EXPRESO_BRASILIA\_deck\project\slides'
open(d + r'\facebook.html', 'w', encoding='utf8').write(slide(
    'facebook', '04 · FACEBOOK', 'Una publicación en <span class="r">Facebook</span>.',
    [[('2,8 mil', 'visualizaciones'), ('2,2 mil', 'alcance')],
     [('34', 'interacciones'), ('1 h 26 min', 'tiempo de reproducción')]],
    '/_blob/a463226743f37e777e16d99b3bc9bf4e', 'Celular con la publicación de Expreso Brasilia en la página de El Universal en Facebook', 'Publicación', 558,
    'Publicación del 18 de noviembre de 2026 · Página de El Universal · Resumen de la publicación',
    'Publicación en Facebook del 18 de noviembre en la página de El Universal. Resumen: 2,8 mil visualizaciones, 2,2 mil de alcance, 34 interacciones y 1 h 26 min de tiempo de reproducción, tal como se muestran en la captura.', EU_E))
open(d + r'\instagram.html', 'w', encoding='utf8').write(slide(
    'instagram', '05 · INSTAGRAM', 'Un <span class="r">carrusel</span> en Instagram.',
    [[('198,3 mil', 'visualizaciones'), ('103.649', 'alcance')],
     [('5.417', 'interacciones'), ('11', 'seguidores')]],
    '/_blob/ba21fa56fc2f36aef77045c5825cff0c', 'Celular con el carrusel de Expreso Brasilia en la cuenta eluniversalctg', 'Carrusel', 604,
    'Publicación del 18 de noviembre de 2026 · eluniversalctg y expresobrasilia · Resumen de la publicación',
    'Carrusel de Instagram publicado el 18 de noviembre en eluniversalctg junto con expresobrasilia. Resumen: 198,3 mil visualizaciones, 103.649 de alcance, 5.417 interacciones y 11 seguidores, tal como se muestran en la captura. Cada cifra es una métrica distinta y no se suman.', EU_E))
print('ok')
