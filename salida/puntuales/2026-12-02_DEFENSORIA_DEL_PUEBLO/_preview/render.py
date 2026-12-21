import os,subprocess,glob
BS=chr(92)
m={'db8be02df039e2f680cfeb3214f8ccfd':'eu_rojo.svg','4e63b76f2c6dafbe538a1df44dd37326':'eu_blanco.svg','c5e422f98a984b74845d00257b0fba19':'ig_reel.jpg','e6d41c2cc2afdbdbd9d25a4988a92eaf':'ig_historia.jpg','e032fc8f98749fa23e0dddde160d138b':'x_post.jpg','a0081f7cd82fafa6368851a7530009d1':'defensoria_logo_azul.svg','d42d1d111037e746f2fc9483127affc2':'defensoria_logo_blanco.svg','39e62e1ae11dc2e96af4c2712ae8c380':'tiktok.jpg','f8a356a765e32f7e0532239b5696b417':'fb_reel.jpg'}
css=open('_deck/project/deck.css',encoding='utf8').read()
edge="C:"+BS+"Program Files (x86)"+BS+"Microsoft"+BS+"Edge"+BS+"Application"+BS+"msedge.exe"
base=os.getcwd().replace(BS,'/')
for f in glob.glob('_deck/project/slides/*.html'):
    n=os.path.basename(f)[:-5]; s=open(f,encoding='utf8').read()
    for k,v in m.items(): s=s.replace('/_blob/'+k,'../_assets_deck/'+v)
    pre='<!doctype html><meta charset=utf8><style>body{margin:0}p,h1,h2,h3{margin:0}aside{display:none}'+css+'section{width:1920px;height:1080px;box-sizing:border-box;position:relative;overflow:hidden}</style>'
    open('_preview/'+n+'.html','w',encoding='utf8').write(pre+s)
    subprocess.run([edge,'--headless','--screenshot='+base+'/_preview/'+n+'.png','--window-size=1920,1080','file:///'+base+'/_preview/'+n+'.html'],capture_output=True)
