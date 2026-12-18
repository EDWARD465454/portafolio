/* Las Bambas · dossier interactivo (datos en lb-data.js, generados desde proyectos/las-bambas/datos) */
(function(){
var root=document.getElementById('lbd');if(!root||!window.LB)return;
var D=window.LB,reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches;
var sel={y:2025,metal:'cobre',qy:2024,ev:0,src:'boletin'};
function L(){return window.lang==='en'?'en':'es'}
function t(a,b){return L()==='en'?b:a}
function n(v,d){return v==null?'—':Number(v).toLocaleString(L()==='en'?'en-US':'es-PE',{maximumFractionDigits:d==null?0:d,minimumFractionDigits:d||0})}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;')}
function A(y){return D.anual.filter(function(r){return r.anio===y})[0]}
function opv(k){return D.op[k]?D.op[k].v:null}
/* contadores */
function count(el){var to=+el.dataset.to,dec=+(el.dataset.dec||0),pre=el.dataset.pre||'',suf=el.dataset.suf||'';
function fm(v){return pre+n(v,dec)+suf}if(reduce){el.textContent=fm(to);return}
var t0=null;function st(ts){if(!t0)t0=ts;var p=Math.min(1,(ts-t0)/1400);el.textContent=fm(to*(1-Math.pow(1-p,3)));if(p<1)requestAnimationFrame(st)}requestAnimationFrame(st)}
/* SVG de barras */
function bars(items,o){o=o||{};var W=(window.innerWidth<600&&items.length<=14)?360:640,H=o.h||280,pl=46,pr=14,pt=22,pb=34,iw=W-pl-pr,ih=H-pt-pb,max=o.max||Math.max.apply(null,items.map(function(i){return i.v||0}).concat([o.guide||0]));
var step=o.step||nice(max,4);max=Math.ceil(max/step)*step;var bw=iw/items.length,s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+esc(o.aria||'')+'">';
for(var g=0;g<=max;g+=step){var y=pt+ih-ih*g/max;s+='<line x1="'+pl+'" x2="'+(W-pr)+'" y1="'+y+'" y2="'+y+'" class="gl"/><text x="'+(pl-6)+'" y="'+(y+3.5)+'" text-anchor="end" class="ax">'+(o.axf?o.axf(g):(o.fmt?o.fmt(g):n(g/1000)+'k'))+'</text>'}
items.forEach(function(it,i){var x=pl+i*bw+bw*.16,w=bw*.68,h=it.v==null?0:ih*it.v/max,y=pt+ih-h,cls='br'+(it.on?' on':'')+(it.dash?' dash':'');
if(it.v!=null)s+='<rect class="'+cls+'" data-k="'+it.k+'" x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="2" style="transform-origin:'+(x+w/2)+'px '+(pt+ih)+'px;animation-delay:'+(i*.05)+'s" tabindex="0" role="button" aria-label="'+esc(it.label+': '+(o.fmt?o.fmt(it.v):n(it.v)))+'"/>';
else s+='<text x="'+(x+w/2)+'" y="'+(pt+ih-6)+'" text-anchor="middle" class="ax">s/d</text>';
s+='<text x="'+(x+w/2)+'" y="'+(H-pb+15)+'" text-anchor="middle" class="'+(it.on?'ax sel':'ax')+'">'+esc(it.label)+'</text>';
if(o.vals&&it.v!=null)s+='<text x="'+(x+w/2)+'" y="'+(y-5)+'" text-anchor="middle" class="vl">'+esc(o.fmt?o.fmt(it.v):n(it.v/1000)+'k')+'</text>'});
return s+'</svg>'}
function nice(max,k){var r=max/k,p=Math.pow(10,Math.floor(Math.log10(r))),f=r/p;return(f<=1?1:f<=2?2:f<=5?5:10)*p}

function render(){
var an=D.anual,cu=A(2025);
var kp=[[cu.cobre,0,'','',t('Cobre en concentrado, 2025','Copper in concentrate, 2025'),' t'],[opv('Mineral extraído 2025')/1e6,1,'','',t('Mineral extraído en 2025 (récord)','Ore mined in 2025 (record)'),' Mt'],
[D.fin.filter(function(r){return r.anio===2025})[0].ingresos,0,'US$ ','',t('Ingresos 2025','Revenue 2025'),' M'],[64,0,'','',t('Margen EBITDA 2025','EBITDA margin 2025'),' %'],
[400000,0,'≈ ','',t('Guía de cobre para 2026','Copper guidance for 2026'),' t'],[5791,0,'','',t('Empleos directos e indirectos (2019)','Direct and indirect jobs (2019)'),'']];
var h='<div class="lbk">'+kp.map(function(k,i){return'<div class="kc" style="--d:'+i*.07+'s"><b data-to="'+k[0]+'" data-dec="'+k[1]+'" data-pre="'+k[2]+'" data-suf="'+k[5]+'">0</b><small>'+k[4]+'</small></div>'}).join('')+'</div>';

/* producción anual */
h+='<div class="lbc card3" id="lbProd"><div class="lbh"><div><h3>'+t('Producción anual de la mina','Annual mine output')+'</h3><p>'+t('Toca una barra para ver el detalle de ese año.','Tap a bar to see that year’s detail.')+'</p></div><div class="seg" role="tablist"><button data-metal="cobre" class="'+(sel.metal==='cobre'?'on':'')+'">'+t('Cobre','Copper')+'</button><button data-metal="moly" class="'+(sel.metal==='moly'?'on':'')+'">'+t('Molibdeno','Molybdenum')+'</button></div></div><div class="lbg"><div class="ch" id="lbBars"></div><div class="pn" id="lbPanel" aria-live="polite"></div></div><p class="src">'+t('Cobre y molibdeno contenidos en concentrado, toneladas. Fuente: informes de MMG (ver «Fuentes»). s/d: sin dato en las fuentes revisadas.','Contained copper and molybdenum in concentrate, tonnes. Source: MMG reports (see “Sources”). n/a: not in the sources reviewed.')+'</p></div>';

/* seguimiento: resumen y panel completo */
h+='<div class="lbc card3 lbcta"><div class="lbh"><div><h3>'+t('Seguimiento completo de la mina','Full follow-up of the mine')+'</h3><p>'+t('Cálculos propios, trimestres, finanzas, hitos, ruta del concentrado, empleo, ficha y fuentes de cada cifra, con los datos y el código.','My own calculations, quarters, finance, milestones, concentrate route, jobs, fact sheet and sources for every figure, with data and code.')+'</p></div></div><div class="df lk"><button class="b" id="lbToggle" type="button">'+t('Ver el panel completo','Show the full panel')+'</button><a class="b" href="https://github.com/EDWARD465454/portafolio/tree/main/proyectos/las-bambas" target="_blank" rel="noopener">'+t('Datos y código en GitHub ↗','Data and code on GitHub ↗')+'</a></div></div>';
h+='<div class="lbmore" id="lbMore">'+analisis();
/* trimestral */
h+='<div class="lbc card3" id="lbQ"><div class="lbh"><div><h3>'+t('Trimestre a trimestre','Quarter by quarter')+'</h3><p>'+t('Los bloqueos y las nuevas fases del tajo se ven en los trimestres.','Blockades and new pit phases show up in the quarters.')+'</p></div><div class="seg" id="lbQy"></div></div><div class="ch" id="lbQb"></div><p class="src" id="lbQn"></p></div>';

/* finanzas */
h+='<div class="lbc card3" id="lbF"><div class="lbh"><div><h3>'+t('Ingresos, EBITDA y costo','Revenue, EBITDA and cost')+'</h3><p>'+t('Años con cifra publicada en los informes revisados.','Years with figures published in the reports reviewed.')+'</p></div></div><div class="lbg2"><div id="lbFin"></div><div id="lbC1"></div></div><p class="src">'+t('Ingresos y EBITDA en millones de US$; costo C1 en US$ por libra de cobre. ene–sep 2026: no auditado.','Revenue and EBITDA in US$ million; C1 cost in US$ per pound of copper. Jan–Sep 2026: unaudited.')+'</p></div>';

/* línea de tiempo */
h+='<div class="lbc card3" id="lbT"><div class="lbh"><div><h3>'+t('Hitos de la operación','Operating milestones')+'</h3><p>'+t('Cada hito con su cifra y su fuente.','Each milestone with its figure and source.')+'</p></div></div><div class="tlr" id="lbTl"></div><div class="tlc" id="lbTc" aria-live="polite"></div></div>';

/* corredor */
h+='<div class="lbc card3" id="lbR"><div class="lbh"><div><h3>'+t('Del tajo al puerto','From the pit to the port')+'</h3><p>'+t('El concentrado viaja por carretera y luego por tren.','The concentrate travels by road, then by rail.')+'</p></div></div>'+route()+'</div>';

/* comunidad */
var e19=D.emp.filter(function(r){return r.anio===2019});
function emv(k,a){return D.emp.filter(function(r){return r.k===k&&r.anio===a})[0]}
h+='<div class="lbc card3" id="lbE"><div class="lbh"><div><h3>'+t('Empleo y comunidad','Jobs and community')+'</h3><p>'+t('Cifras del Informe de Sostenibilidad de Las Bambas 2019 (último que revisé en detalle).','Figures from the Las Bambas 2019 Sustainability Report (the latest I reviewed in detail).')+'</p></div></div><div class="lbk sm">'+
[[emv("Empleos directos e indirectos",2019).v,0,'',t('empleos directos e indirectos','direct and indirect jobs')],[emv('Empleados locales',2019).v,0,'',t('empleados locales','local employees')],[emv('Mujeres entre los empleados locales',2019).v,0,'',t('mujeres entre los locales','women among locals')],[16.0,1,'US$ ',t('M de inversión social, 2019','M social investment, 2019')],[emv('Familias del programa de cultivos andinos',2019).v,0,'+',t('familias en cultivos andinos','families in Andean crops')],[emv('Participantes del programa de becas',2019).v,0,'',t('participantes en becas','scholarship participants')]].map(function(k,i){return'<div class="kc" style="--d:'+i*.06+'s"><b data-to="'+k[0]+'" data-dec="'+k[1]+'" data-pre="'+k[2]+'">0</b><small>'+k[3]+'</small></div>'}).join('')+'</div>'+
'<div class="loc"><span>'+t('Participación local en la plantilla','Local share of the workforce')+'</span><div class="bar"><i style="--w:24%"></i></div><b>24 %</b></div><p class="src">'+t('Inversión social 2019: US$ 16.05 M, frente a US$ 15.34 M en 2018. Para 2020, Andina recoge unos 6,369 empleos directos e indirectos, con 25 % de Apurímac.','Social investment 2019: US$ 16.05 M, vs US$ 15.34 M in 2018. For 2020, Andina reports about 6,369 direct and indirect jobs, 25% from Apurímac.')+'</p></div>';

/* ficha + propiedad */
h+='<div class="lbc card3" id="lbO"><div class="lbh"><div><h3>'+t('Ficha de la mina','Mine fact sheet')+'</h3></div></div><div class="own"><div class="ob" role="img" aria-label="'+t('Propiedad','Ownership')+'"><i style="--w:62.5%;--c:#b4572b" title="MMG 62.5 %"><span>MMG 62.5 %</span></i><i style="--w:22.5%;--c:#22365a" title="CNIC 22.5 %"><span>CNIC 22.5 %</span></i><i style="--w:15%;--c:#c28a2c" title="CITIC Metal 15 %"><span>CITIC 15 %</span></i></div></div><div class="fx">'+
[[t('Ubicación','Location'),t('Apurímac: Challhuahuacho, Tambobamba y Coyllurqui (Cotabambas) y Progreso (Grau). A 3,800–4,600 m s. n. m., unos 75 km al suroeste de Cusco.','Apurímac: Challhuahuacho, Tambobamba and Coyllurqui (Cotabambas) and Progreso (Grau). At 3,800–4,600 m a.s.l., about 75 km southwest of Cusco.')],
[t('Método','Method'),t('Tajo abierto con tres depósitos: Ferrobamba, Chalcobamba (en minado desde 2024) y Sulfobamba (futuro).','Open pit with three deposits: Ferrobamba, Chalcobamba (mined since 2024) and Sulfobamba (future).')],
[t('Planta','Plant'),t('Concentradora de 145,000 t por día de capacidad instalada (Andina, 2022).','Concentrator with 145,000 t per day installed capacity (Andina, 2022).')],
[t('Reservas','Reserves'),t('6.882 Mt de cobre en reservas y 10.649 Mt en recursos, al 30 de junio de 2018 (100 %). MMG hablaba de más de 20 años de vida con esas reservas.','6.882 Mt of copper in reserves and 10.649 Mt in resources, at 30 June 2018 (100% basis). MMG cited 20+ years of mine life on those reserves.')],
[t('Operador','Operator'),t('MMG Limited (62.5 %), con CNIC (22.5 %) y CITIC Metal (15 %).','MMG Limited (62.5%), with CNIC (22.5%) and CITIC Metal (15%).')],
[t('Inversión','Investment'),t('Unos US$ 10,000 millones invertidos para poner en marcha la mina (Andina, 2022).','About US$ 10,000 million invested to start the mine (Andina, 2022).')]].map(function(r){return'<div><small>'+r[0]+'</small><p>'+r[1]+'</p></div>'}).join('')+'</div></div>';

/* fuentes */
h+='<div class="lbc card3" id="lbS"><div class="lbh"><div><h3>'+t('Boletines, informes y noticias','Bulletins, reports and news')+'</h3><p>'+t('Enlaces a las fuentes de cada cifra de esta sección.','Links to the source of every figure in this section.')+'</p></div><div class="seg" id="lbSg"></div></div><ul class="lbsl" id="lbSl"></ul><div class="cdl"><b>'+t('Datos','Data')+'</b><span>'+t('Los CSV con cada cifra y su fuente, y los scripts de los gráficos, están en GitHub.','The CSVs with every figure and its source, and the chart scripts, are on GitHub.')+'</span><a class="b" href="https://github.com/EDWARD465454/portafolio/tree/main/proyectos/las-bambas" target="_blank" rel="noopener">GitHub ↗</a></div></div>';
h+='</div>';
root.innerHTML=h;
var tg=document.getElementById('lbToggle'),lab=function(){tg.textContent=root.classList.contains('openmore')?t('Ocultar el panel completo','Hide the full panel'):t('Ver el panel completo','Show the full panel')};lab();tg.addEventListener('click',function(){root.classList.toggle('openmore');lab()});
[].forEach.call(root.querySelectorAll('[data-zl]'),function(im){im.addEventListener('click',function(){var d=document.getElementById('lb');d.classList.add('wide');d.querySelector('img').src=im.getAttribute('src');try{d.showModal()}catch(e){d.setAttribute('open','')}})});
draw();
}
function analisis(){var cu={},f={};D.anual.forEach(function(r){cu[r.anio]=r.cobre});D.fin.forEach(function(r){f[r.anio]=r});
var cagr=Math.pow(cu[2025]/cu[2016],1/9)-1,dd=cu[2022]/cu[2017]-1,rc=cu[2025]/cu[2022]-1,y=[];for(var a=2017;a<=2025;a++)y.push(cu[a]/cu[a-1]-1);
var m=y.reduce(function(p,q){return p+q},0)/y.length,sd=Math.sqrt(y.reduce(function(p,q){return p+(q-m)*(q-m)},0)/(y.length-1));
var et=function(a){return f[a].ebitda*1e6/cu[a]},lev=(f[2025].ebitda/f[2024].ebitda-1)/(cu[2025]/cu[2024]-1);
var p=function(v,d){return(v>=0?'+':'−')+n(Math.abs(v)*100,d||1)+' %'};
var k=[[n(cagr*100,1)+' %',t('Crecimiento anual de la producción, 2016–2025','Annual output growth, 2016–2025')],[p(dd),t('Del pico de 2017 al valle de 2022','From the 2017 peak to the 2022 trough')],[p(rc),t('Recuperación de 2022 a 2025','Recovery from 2022 to 2025')],['US$ '+n(et(2025)),t('EBITDA por tonelada de cobre, 2025 (2018: US$ '+n(et(2018))+')','EBITDA per tonne of copper, 2025 (2018: US$ '+n(et(2018))+')')],[n(lev,1)+'×',t('Apalancamiento operativo 2025: el EBITDA subió '+p(f[2025].ebitda/f[2024].ebitda-1,0)+' con '+p(cu[2025]/cu[2024]-1,0)+' de producción','Operating leverage 2025: EBITDA rose '+p(f[2025].ebitda/f[2024].ebitda-1,0)+' on '+p(cu[2025]/cu[2024]-1,0)+' output')],[n(sd*100,1)+' pts',t('Volatilidad interanual de la producción','Year-on-year volatility of output')]];
return'<div class="lbc card3" id="lbA"><div class="lbh"><div><h3>'+t('Lo que sale de las cifras','What the figures say')+'</h3><p>'+t('Cálculos propios con las cifras publicadas por MMG.','My own calculations on the figures published by MMG.')+'</p></div></div><div class="lbk sm">'+k.map(function(x){return'<div class="kc"><b>'+x[0]+'</b><small>'+x[1]+'</small></div>'}).join('')+'</div><img class="lbfig" data-zl src="img/fig/lasbambas-4-analisis.png" alt="'+t('Producción de cobre con 2017 = 100 y EBITDA por tonelada','Copper output indexed to 2017 = 100 and EBITDA per tonne')+'" loading="lazy"><p class="lbnote">'+t('El salto del EBITDA en 2025 mezcla volumen, precios y un costo C1 menor (1.51 → 1.12 US$/lb); con tres años con dato no se separa cada efecto. Los ingresos incluyen subproductos.','The 2025 EBITDA jump mixes volume, prices and a lower C1 cost (1.51 → 1.12 US$/lb); with three years of data each effect cannot be separated. Revenue includes by-products.')+' <a href="https://github.com/EDWARD465454/portafolio/blob/main/proyectos/las-bambas/docs/analisis-cuantitativo.md" target="_blank" rel="noopener">'+t('Método y código ↗','Method and code ↗')+'</a></p></div>'}
function route(){var tr=t('camión · más de 460 km','truck · 460+ km'),rl=t('ferrocarril','rail');
return'<div class="rt"><svg viewBox="0 0 640 170" role="img" aria-label="'+t('Ruta del concentrado: mina, Pillones, Matarani','Concentrate route: mine, Pillones, Matarani')+'"><path id="rp1" d="M60 110 C 150 40, 250 140, 330 80" class="r1"/><path id="rp2" d="M330 80 C 420 30, 500 120, 580 70" class="r2"/>'+
'<g class="nd" data-i="0" tabindex="0"><circle cx="60" cy="110" r="9"/><text x="60" y="140" text-anchor="middle">'+t('Mina','Mine')+'</text></g><g class="nd" data-i="1" tabindex="0"><circle cx="330" cy="80" r="9"/><text x="330" y="110" text-anchor="middle">Pillones</text></g><g class="nd" data-i="2" tabindex="0"><circle cx="580" cy="70" r="9"/><text x="580" y="100" text-anchor="middle">Matarani</text></g>'+
'<text x="190" y="42" text-anchor="middle" class="rl">'+tr+'</text><text x="455" y="28" text-anchor="middle" class="rl">'+rl+'</text><circle r="4.5" class="tk"><animateMotion dur="5s" repeatCount="indefinite" path="M60 110 C 150 40, 250 140, 330 80"/></circle><circle r="4.5" class="tk t2"><animateMotion dur="4s" repeatCount="indefinite" path="M330 80 C 420 30, 500 120, 580 70"/></circle></svg><div class="rn" id="lbRn" aria-live="polite"></div></div><div class="lbk sm">'+
[[3,t('regiones','regions')],[4,t('provincias','provinces')],[14,t('distritos','districts')],[49,t('comunidades por donde pasa','communities along the road')],[60,t('km de vía pública con micropavimento','km of public road micro-paved')]].map(function(k,i){return'<div class="kc" style="--d:'+i*.06+'s"><b data-to="'+k[0]+'">0</b><small>'+k[1]+'</small></div>'}).join('')+'</div><p class="src">'+t('Fuente: Informe de Sostenibilidad Las Bambas 2019. El esquema no está a escala.','Source: Las Bambas 2019 Sustainability Report. The diagram is not to scale.')+'</p>'}
var RN=[function(){return t('Mina: tajo abierto en Cotabambas y Grau, entre 3,800 y 4,600 m de altitud.','Mine: open pit in Cotabambas and Grau, between 3,800 and 4,600 m altitude.')},function(){return t('Pillones (Arequipa): estación de transferencia. El tramo por carretera supera los 460 km y cruza 3 regiones, 4 provincias, 14 distritos y 49 comunidades.','Pillones (Arequipa): transfer station. The road leg exceeds 460 km and crosses 3 regions, 4 provinces, 14 districts and 49 communities.')},function(){return t('Matarani: desde Pillones el concentrado sigue por ferrocarril hasta el puerto de Matarani.','Matarani: from Pillones the concentrate continues by rail to the port of Matarani.')}];

function draw(){
/* barras anuales */
var items,fm;
if(sel.metal==='cobre'){items=D.anual.map(function(r){return{k:r.anio,label:String(r.anio),v:r.cobre,on:r.anio===sel.y}});items.push({k:2026,label:'2026',v:400000,dash:true,on:sel.y===2026});fm=null}
else{items=D.anual.map(function(r){return{k:r.anio,label:String(r.anio),v:r.moly,on:r.anio===sel.y}});fm=null}
var el=document.getElementById('lbBars');el.innerHTML=bars(items,{aria:t('Producción anual','Annual output'),guide:0,vals:false});
[].forEach.call(el.querySelectorAll('.br'),function(b){var go=function(){sel.y=+b.dataset.k;draw()};b.addEventListener('click',go);b.addEventListener('mouseenter',function(){if(sel.y!==+b.dataset.k){sel.y=+b.dataset.k;panel();mark()}});b.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();go()}})});
panel();
/* trimestral */
var ys=[2019,2022,2024,2025,2026],sg=document.getElementById('lbQy');sg.innerHTML=ys.map(function(y){return'<button data-y="'+y+'" class="'+(y===sel.qy?'on':'')+'">'+y+'</button>'}).join('');
[].forEach.call(sg.querySelectorAll('button'),function(b){b.addEventListener('click',function(){sel.qy=+b.dataset.y;drawQ(sg)})});
drawQ(sg);
/* finanzas */
var f=D.fin.filter(function(r){return r.ingresos!=null}),mx=Math.max.apply(null,f.map(function(r){return r.ingresos}));
document.getElementById('lbFin').innerHTML='<div class="fb">'+f.map(function(r,i){return'<div class="fr" style="--d:'+i*.12+'s"><b>'+r.anio+'</b><div class="bb"><i class="rev" style="--w:'+(r.ingresos/mx*100)+'%"><span>'+n(r.ingresos)+'</span></i></div><div class="bb"><i class="ebt" style="--w:'+(r.ebitda/mx*100)+'%"><span>'+n(r.ebitda)+'</span></i></div><em>'+t('margen ','margin ')+n(r.ebitda/r.ingresos*100)+' %</em></div>'}).join('')+'<div class="lg"><i class="rev"></i>'+t('Ingresos','Revenue')+'<i class="ebt"></i>EBITDA</div></div>';
var c=D.fin.filter(function(r){return r.c1!=null}),pts=c.map(function(r){return[String(r.anio),r.c1,false]});pts.push(['2026*',D.op['Costo C1 ene-sep 2026 (no auditado)'].v,true]);
document.getElementById('lbC1').innerHTML=dots(pts);
/* hitos */
var tl=document.getElementById('lbTl');tl.innerHTML=D.hitos.map(function(r,i){return'<button class="'+(i===sel.ev?'on':'')+'" data-i="'+i+'"><i></i><span>'+r.anio+'</span></button>'}).join('');
[].forEach.call(tl.querySelectorAll('button'),function(b){b.addEventListener('click',function(){sel.ev=+b.dataset.i;ev()})});ev();
/* ruta */
[].forEach.call(root.querySelectorAll('.nd'),function(g){var go=function(){document.getElementById('lbRn').innerHTML=RN[+g.dataset.i]();[].forEach.call(root.querySelectorAll('.nd'),function(x){x.classList.toggle('on',x===g)})};g.addEventListener('mouseenter',go);g.addEventListener('focus',go);g.addEventListener('click',go)});
document.getElementById('lbRn').innerHTML=RN[0]();root.querySelector('.nd').classList.add('on');
/* fuentes */
var gs=[['boletin',t('Boletines','Bulletins')],['informe',t('Informes','Reports')],['sostenibilidad',t('Sostenibilidad','Sustainability')],['noticia',t('Noticias','News')],['datos',t('Datos','Data')],['sitio',t('Sitio','Site')]];
var sgg=document.getElementById('lbSg');sgg.innerHTML=gs.map(function(g){return'<button data-g="'+g[0]+'" class="'+(g[0]===sel.src?'on':'')+'">'+g[1]+'</button>'}).join('');
function sl(){document.getElementById('lbSl').innerHTML=D.fuentes.filter(function(r){return r.g===sel.src}).map(function(r){return'<li><a href="'+r.url+'" target="_blank" rel="noopener"><b>'+esc(r.t)+'</b><span>'+esc(r.e)+(r.ok?'':' · '+t('lectura sugerida','suggested reading'))+'</span><i>↗</i></a></li>'}).join('')}
[].forEach.call(sgg.querySelectorAll('button'),function(b){b.addEventListener('click',function(){sel.src=b.dataset.g;[].forEach.call(sgg.querySelectorAll('button'),function(x){x.classList.toggle('on',x===b)});sl()})});sl();
/* segmento metal */
[].forEach.call(root.querySelectorAll('[data-metal]'),function(b){b.addEventListener('click',function(){sel.metal=b.dataset.metal;if(!A(sel.y)||A(sel.y)[sel.metal==='moly'?'moly':'cobre']==null)sel.y=2025;render();arm()})});
arm()}
function mark(){var el=document.getElementById('lbBars');[].forEach.call(el.querySelectorAll('.br'),function(b){b.classList.toggle('on',+b.dataset.k===sel.y)});[].forEach.call(el.querySelectorAll('text.ax'),function(x){x.classList.toggle('sel',x.textContent===String(sel.y))})}
function panel(){var r=A(sel.y),p=document.getElementById('lbPanel'),k=sel.metal==='moly'?'moly':'cobre',nm=k==='moly'?t('Molibdeno','Molybdenum'):t('Cobre','Copper');
if(sel.y===2026){p.innerHTML='<small>2026</small><b>≈ 400,000 t</b><span>'+t('Guía de MMG para el año (rango previo: 380,000–400,000 t).','MMG guidance for the year (earlier range: 380,000–400,000 t).')+'</span><em>'+t('Ene–sep 2026: ','Jan–Sep 2026: ')+n(opv('Cobre acumulado ene-sep 2026'))+' t · '+t('ene–sep 2025: ','Jan–Sep 2025: ')+n(opv('Cobre acumulado ene-sep 2025'))+' t</em><u>MMG · '+t('informe de producción 3T 2026','3Q 2026 production report')+'</u>';mark();return}
if(!r){return}var prev=A(sel.y-1),d=prev&&prev[k]!=null&&r[k]!=null?(r[k]/prev[k]-1)*100:null,hs=D.hitos.filter(function(h){return h.anio===sel.y});
p.innerHTML='<small>'+sel.y+' · '+nm+'</small><b>'+n(r[k])+' t</b>'+(d!=null?'<span class="'+(d>=0?'up':'dn')+'">'+(d>=0?'▲ ':'▼ ')+n(Math.abs(d),1)+' % '+t('frente a','vs')+' '+(sel.y-1)+'</span>':'<span>'+t('Sin año anterior comparable.','No comparable prior year.')+'</span>')+(hs.length&&k==='cobre'?'<em>'+hs.map(function(h){return esc(L()==='en'?h.t_en:h.t_es)}).join(' · ')+'</em>':'')+'<u>'+esc(r.fuente)+'</u>';mark()}
function drawQ(sg){[].forEach.call(sg.querySelectorAll('button'),function(b){b.classList.toggle('on',+b.dataset.y===sel.qy)});
var rows=D.trim.filter(function(r){return r.anio===sel.qy}),items=[1,2,3,4].map(function(q){var r=rows.filter(function(x){return x.q===q})[0];return{k:q,label:'T'+q+(L()==='en'?'':'')+' '+sel.qy,v:r?r.cobre:null,on:false}});
if(L()==='en')items.forEach(function(i){i.label=i.label.replace('T','Q')});
document.getElementById('lbQb').innerHTML=bars(items,{aria:t('Producción trimestral','Quarterly output'),vals:true,fmt:function(v){return v>=1000?n(v/1000,1)+'k':n(v)},axf:function(g){return n(g/1000)+'k'},step:25000,max:120000,h:250});
var note='';if(sel.qy===2025)note=t('Los dos primeros trimestres de 2025 no figuran por separado en los informes revisados; juntos suman ','The first two quarters of 2025 are not shown separately in the reports reviewed; together they total ')+n(opv('Cobre acumulado ene-sep 2025')-D.trim.filter(function(r){return r.anio===2025&&r.q===3})[0].cobre)+' t.';
else if(sel.qy===2026)note=t('Cuarto trimestre pendiente de publicación. Acumulado ene–sep: ','Fourth quarter not yet published. Jan–Sep total: ')+n(opv('Cobre acumulado ene-sep 2026'))+' t.';
else if(sel.qy===2022)note=t('El segundo trimestre de 2022 cayó por un paro de más de 50 días.','The second quarter of 2022 fell because of a shutdown of over 50 days.');
else if(sel.qy===2019)note=t('En 2019 la logística de salida estuvo restringida más de 100 días.','In 2019 outbound logistics were restricted for over 100 days.');
else if(sel.qy===2024)note=t('El cuarto trimestre de 2024, con Chalcobamba, fue el mayor desde 2019.','Q4 2024, with Chalcobamba, was the highest since 2019.');
document.getElementById('lbQn').innerHTML=t('Cobre contenido en concentrado, toneladas. ','Contained copper in concentrate, tonnes. ')+note;arm()}
function dots(p){var W=320,H=200,pl=34,pr=14,pt=22,pb=30,iw=W-pl-pr,ih=H-pt-pb,mx=1.8,s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+t('Costo C1','C1 cost')+'">',pts=[];
for(var g=0;g<=1.8;g+=.6){var y=pt+ih-ih*g/mx;s+='<line x1="'+pl+'" x2="'+(W-pr)+'" y1="'+y+'" y2="'+y+'" class="gl"/><text x="'+(pl-5)+'" y="'+(y+3.5)+'" text-anchor="end" class="ax">'+g.toFixed(1)+'</text>'}
s+='<text x="'+pl+'" y="12" class="ax">'+t('Costo C1 (US$/lb)','C1 cost (US$/lb)')+'</text>';
p.forEach(function(r,i){var x=pl+iw*(i+.5)/p.length,y=pt+ih-ih*r[1]/mx;pts.push([x,y,r])});
var ln=pts.filter(function(q){return!q[2][2]}).map(function(q){return q[0]+','+q[1]}).join(' ');
s+='<polyline points="'+ln+'" class="cl"/>';
pts.forEach(function(q,i){s+='<circle cx="'+q[0]+'" cy="'+q[1]+'" r="5" class="cd'+(q[2][2]?' h':'')+'" style="animation-delay:'+(.4+i*.1)+'s"><title>'+q[2][0]+': US$ '+q[2][1].toFixed(2)+'/lb</title></circle><text x="'+q[0]+'" y="'+(q[1]-10)+'" text-anchor="middle" class="vl">'+q[2][1].toFixed(2)+'</text><text x="'+q[0]+'" y="'+(H-pb+15)+'" text-anchor="middle" class="ax">'+q[2][0]+'</text>'});
return s+'</svg>'}
function ev(){var tl=document.getElementById('lbTl');[].forEach.call(tl.querySelectorAll('button'),function(b){b.classList.toggle('on',+b.dataset.i===sel.ev)});var r=D.hitos[sel.ev],c=document.getElementById('lbTc');
c.classList.remove('sw');void c.offsetWidth;c.classList.add('sw');c.innerHTML='<small>'+r.anio+'</small><h4>'+esc(L()==='en'?r.t_en:r.t_es)+'</h4><p>'+esc(L()==='en'?r.d_en:r.d_es)+'</p><u>'+esc(r.fuente)+'</u>'}
/* animación al entrar en pantalla */
var ob=null;
function arm(){var cards=root.querySelectorAll('.lbk,.lbc');if(!('IntersectionObserver' in window)||reduce){[].forEach.call(cards,function(c){c.classList.add('in');[].forEach.call(c.querySelectorAll('b[data-to]'),function(b){if(!b.dataset.d){b.dataset.d=1;count(b)}})});return}
if(ob)ob.disconnect();ob=new IntersectionObserver(function(es){es.forEach(function(en){if(!en.isIntersecting)return;var c=en.target;c.classList.add('in');[].forEach.call(c.querySelectorAll('b[data-to]'),function(b){if(!b.dataset.d){b.dataset.d=1;count(b)}});ob.unobserve(c)})},{threshold:.2});[].forEach.call(cards,function(c){if(!c.classList.contains('in'))ob.observe(c)})}
window.lbRender=render;
render();
})();
