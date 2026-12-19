/* Visor de imágenes: ajusta la imagen a la pantalla y permite agrandar o reducir (botones, pellizco, doble toque, Ctrl+rueda). */
(function () {
  var dlg = document.getElementById('lb'); if (!dlg) return;
  var wrap = dlg.querySelector('.lbw'), img = wrap.querySelector('img'), close = document.getElementById('lbx');
  var bar = document.createElement('div'); bar.id = 'lbc';
  bar.innerHTML = '<button type="button" data-a="-" aria-label="−">−</button><output id="lbp">100 %</output><button type="button" data-a="+" aria-label="+">+</button><button type="button" data-a="0" aria-label="1:1">⤢</button>';
  dlg.appendChild(bar);
  var out = bar.querySelector('output'), fit = 0, z = 1, MIN = .6, MAX = 4, ratio = 1;
  function layout() {
    if (!img.naturalWidth) return;
    ratio = img.naturalWidth / img.naturalHeight;
    var cw = wrap.clientWidth - 16, ch = wrap.clientHeight - 84;
    fit = Math.max(120, Math.min(cw, ch * ratio, img.naturalWidth));
    apply(z, true);
  }
  function apply(nz, keep) {
    var old = z; z = Math.max(MIN, Math.min(MAX, nz));
    var cx = wrap.scrollLeft + wrap.clientWidth / 2, cy = wrap.scrollTop + wrap.clientHeight / 2, k = z / old;
    img.style.width = Math.round(fit * z) + 'px'; img.style.maxWidth = 'none'; img.style.maxHeight = 'none';
    if (!keep) { wrap.scrollLeft = cx * k - wrap.clientWidth / 2; wrap.scrollTop = cy * k - wrap.clientHeight / 2; }
    out.textContent = Math.round(z * 100) + ' %';
  }
  function movil(src) { return window.innerWidth <= 640 && /img\/fig\/[^/]+\.(png|svg)$/.test(src) && !/-m\.(png|svg)$/.test(src) ? src.replace(/\.(png|svg)$/, '-m.$1') : src; }
  window.openLb = function (src, alt) {
    z = 1; img.style.width = ''; img.alt = alt || '';
    img.onload = function () { layout(); wrap.scrollLeft = 0; wrap.scrollTop = 0; };
    img.onerror = function () { if (/-m\.(png|svg)$/.test(img.src)) img.src = img.src.replace(/-m\.(png|svg)$/, '.$1'); };
    img.src = movil(src);
    try { dlg.showModal(); } catch (e) { dlg.setAttribute('open', ''); }
    if (img.complete) layout();
  };
  bar.addEventListener('click', function (e) {
    var a = e.target.getAttribute && e.target.getAttribute('data-a'); if (!a) return; e.stopPropagation();
    apply(a === '+' ? z * 1.35 : a === '-' ? z / 1.35 : 1);
    if (a === '0') { wrap.scrollLeft = 0; wrap.scrollTop = 0; }
  });
  wrap.addEventListener('click', function (e) { if (e.target === wrap) dlg.close(); });
  close.addEventListener('click', function () { dlg.close(); });
  img.addEventListener('dblclick', function () { apply(z > 1.2 ? 1 : 2.5); });
  wrap.addEventListener('wheel', function (e) { if (e.ctrlKey || e.metaKey) { e.preventDefault(); apply(z * (e.deltaY < 0 ? 1.12 : 1 / 1.12)); } }, { passive: false });
  var d0 = 0, z0 = 1, last = 0;
  wrap.addEventListener('touchstart', function (e) {
    if (e.touches.length === 2) { d0 = Math.hypot(e.touches[0].clientX - e.touches[1].clientX, e.touches[0].clientY - e.touches[1].clientY); z0 = z; }
    else if (e.touches.length === 1) { var t = Date.now(); if (t - last < 300) apply(z > 1.2 ? 1 : 2.5); last = t; }
  }, { passive: true });
  wrap.addEventListener('touchmove', function (e) {
    if (e.touches.length === 2 && d0) { e.preventDefault(); apply(z0 * Math.hypot(e.touches[0].clientX - e.touches[1].clientX, e.touches[0].clientY - e.touches[1].clientY) / d0); }
  }, { passive: false });
  wrap.addEventListener('touchend', function () { d0 = 0; });
  window.addEventListener('resize', function () { if (dlg.open) layout(); });
  document.addEventListener('keydown', function (e) { if (!dlg.open) return; if (e.key === '+' || e.key === '=') apply(z * 1.35); else if (e.key === '-') apply(z / 1.35); else if (e.key === '0') apply(1); });
})();
