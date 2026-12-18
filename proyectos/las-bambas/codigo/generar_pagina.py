"""Genera las-bambas/index.html (la página propia de Las Bambas) a partir de index.html.
Reutiliza los estilos y la cabecera del portafolio, más las-bambas/lb.css y las-bambas/lb.js.
Uso: python3 proyectos/las-bambas/codigo/generar_pagina.py"""
import os, re
RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
src = open(os.path.join(RAIZ, 'index.html'), encoding='utf8').read()
head = src[:src.index('</head>')]
styles = ''.join(re.findall(r'<style>.*?</style>', src[:src.index('<script')], flags=re.S))
fonts = ''.join(re.findall(r'<link rel="(?:preconnect|stylesheet)"[^>]*>|<link href="https://fonts[^>]*>', head))
nav = re.search(r'<header class="nav">.*?</header>', src, flags=re.S).group(0)
nav = nav.replace('href="#inicio"', 'href="./"')
nav = re.sub(r'<a class="l" href="#(?!bambas)([a-z]+)"', r'<a class="l" href="./#\1"', nav)
nav = nav.replace('<a class="l" href="#bambas"', '<a class="l" href="./las-bambas/"')
sec = re.search(r'<section class="s" id="bambas">.*?</section>', src, flags=re.S).group(0)
sec = re.sub(r'<div class="lbd" id="lbd">.*?</div></div></section>$', '', sec, flags=re.S) if False else sec
sec = sec.replace('href="#ejercicio"', 'href="./#ejercicio"')
# quita el aviso de CTA (solo existe en el portafolio) y deja el contenedor del dossier
sec = re.sub(r'<div class="lbcta2.*?</div></div>(?=</div></section>)', '<div class="lbd openmore" id="lbd"></div>', sec, flags=re.S)
if 'id="lbd"' not in sec:
    sec = sec.replace('</div></section>', '<div class="lbd openmore" id="lbd"></div></div></section>')
# diccionario EN solo con las claves usadas
used = set(re.findall(r'data-i="([a-z0-9_]+)"', nav + sec))
en_block = re.search(r'var EN=\{(.*?)\};\n', src, flags=re.S).group(1)
pairs = dict(re.findall(r'([a-zA-Z0-9_]+):"((?:[^"\\]|\\.)*)"', en_block))
en = ','.join('%s:"%s"' % (k, pairs[k]) for k in sorted(used) if k in pairs)
back = ('<div class="df lk" style="margin:22px 0 30px"><a class="b" href="./">← <span data-i="lb_back">Portafolio</span></a>'
        '<a class="b" href="https://github.com/EDWARD465454/portafolio/tree/main/proyectos/las-bambas" target="_blank" rel="noopener">'
        '<span data-i="lb_gh">Datos y código en GitHub</span> ↗</a></div>')
sec = sec.replace('<div class="bm rv">', back + '<div class="bm rv">', 1)
en += ',lb_back:"Portfolio",lb_gh:"Data and code on GitHub"'
page = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Las Bambas · cifras públicas y seguimiento · Edu Mataqque</title>
<meta name="description" content="Producción, finanzas, empleo y logística de la mina Las Bambas (Apurímac), con la fuente de cada cifra, datos y código.">
<base href="../">
<link rel="icon" type="image/svg+xml" href="favicon.svg">
{fonts}
{styles}
<link rel="stylesheet" href="las-bambas/lb.css">
<style>#lbToggle,.lbcta{{display:none!important}}</style>
</head>
<body>
{nav}
<main>
{sec}
</main>
<dialog id="lb" aria-label="Imagen ampliada"><button id="lbx" type="button" aria-label="Cerrar">×</button><div class="lbw"><img alt=""></div></dialog>
<script>
var lang='es';try{{lang=localStorage.getItem('lang')==='en'?'en':'es'}}catch(e){{}}window.lang=lang;
var EN={{{en}}};
</script>
<script src="lb-data.js"></script>
<script src="las-bambas/lb.js"></script>
<script>
(function(){{
var nodes=[].slice.call(document.querySelectorAll('[data-i]')),es={{}};nodes.forEach(function(n){{es[n.dataset.i]=n.innerHTML}});
function setLang(l){{window.lang=l;document.documentElement.lang=l;nodes.forEach(function(n){{var k=n.dataset.i,v=l==='en'?EN[k]:es[k];if(v!=null)n.innerHTML=v}});
[].forEach.call(document.querySelectorAll('.lang button'),function(b){{b.setAttribute('aria-pressed',b.dataset.lang===l?'true':'false')}});
try{{localStorage.setItem('lang',l)}}catch(e){{}}if(window.lbRender)window.lbRender()}}
[].forEach.call(document.querySelectorAll('.lang button'),function(b){{b.addEventListener('click',function(){{setLang(b.dataset.lang)}})}});
if(window.lang==='en')setLang('en');
var lb=document.getElementById('lb');
function open(src,alt,wide){{lb.classList.toggle('wide',!!wide);lb.querySelector('img').src=src;lb.querySelector('img').alt=alt||'';try{{lb.showModal()}}catch(e){{lb.setAttribute('open','')}}}}
[].forEach.call(document.querySelectorAll('[data-zoom]'),function(f){{f.addEventListener('click',function(){{var im=f.querySelector('img');open(f.dataset.zoom,im?im.alt:'')}})}});
lb.addEventListener('click',function(){{lb.close()}});document.getElementById('lbx').addEventListener('click',function(){{lb.close()}});
var rv=[].slice.call(document.querySelectorAll('.rv'));
if('IntersectionObserver' in window){{rv.forEach(function(e){{if(e.getBoundingClientRect().top>innerHeight*.92)e.classList.add('pre')}});
var io=new IntersectionObserver(function(x){{x.forEach(function(en){{if(en.isIntersecting){{en.target.classList.remove('pre');io.unobserve(en.target)}}}})}},{{threshold:.1}});
rv.forEach(function(e){{if(e.classList.contains('pre'))io.observe(e)}})}}
}})();
</script>
</body>
</html>
'''
os.makedirs(os.path.join(RAIZ, 'las-bambas'), exist_ok=True)
open(os.path.join(RAIZ, 'las-bambas', 'index.html'), 'w', encoding='utf8').write(page)
print('las-bambas/index.html', len(page) // 1024, 'KB')
