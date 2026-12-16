// NaranjOS · pulido de la web (7z33): reorganiza el menú (principales + «Más» + GitHub + Descargar), luz bajo el cursor en las tarjetas,
// grano de película y botón de volver arriba. Todo es opcional: sin JS la web queda como estaba.
(function () {
  'use strict';
  var quieto = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fino = window.matchMedia && window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html) e.innerHTML = html; return e; }
  function fichero(a) { return (a.getAttribute('href') || '').split('#')[0]; }

  function menu() {
    var n = document.querySelector('nav'); if (!n || n.getAttribute('data-pulido')) return; n.setAttribute('data-pulido', '1');
    var enlaces = [].slice.call(n.children).filter(function (x) { return x.tagName === 'A' && !x.classList.contains('marca'); });
    var idioma = n.querySelector('button'), mas = ['estado.html', 'privacidad.html', 'licencias.html'], menosEn = [], gh = null;
    enlaces.forEach(function (a) {
      var f = fichero(a), h = a.getAttribute('href') || '';
      if (f === 'index.html' || h === './') { a.remove(); return; }                 // el logo ya lleva a Inicio
      if (h.indexOf('github.com') >= 0) { gh = a; a.remove(); return; }
      if (mas.indexOf(f) >= 0) { menosEn.push(a); a.remove(); }
    });
    var enIndice = !!document.getElementById('descarga');
    var grupo = el('div', 'nav-mas'), b = el('button', 'mas-b', '<span data-es>Más</span><span data-en>More</span><i></i>');
    b.type = 'button'; b.setAttribute('aria-haspopup', 'true'); b.setAttribute('aria-expanded', 'false');
    var caja = el('div', 'mas-m'); menosEn.forEach(function (a) { caja.appendChild(a); if (a.classList.contains('activa')) b.classList.add('activa'); });
    grupo.appendChild(b); grupo.appendChild(caja);
    function abre(si) { grupo.classList.toggle('abierto', si); b.setAttribute('aria-expanded', si ? 'true' : 'false'); }
    b.addEventListener('click', function (e) { e.stopPropagation(); abre(!grupo.classList.contains('abierto')); });
    document.addEventListener('click', function (e) { if (!grupo.contains(e.target)) abre(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') abre(false); });
    var fila = el('div', 'nav-links');                                              // los enlaces van juntos: en el móvil pasan a una fila que se desliza
    enlaces.forEach(function (a) { if (a.parentNode === n) fila.appendChild(a); });
    fila.appendChild(grupo);
    var marcaEl = n.querySelector('.marca'); n.insertBefore(fila, marcaEl ? marcaEl.nextSibling : n.firstChild);
    if (gh) {
      gh.classList.add('nav-gh'); gh.setAttribute('aria-label', 'GitHub'); gh.setAttribute('title', 'GitHub');
      gh.innerHTML = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82a7.6 7.6 0 0 1 4 0c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8z"/></svg>';
      n.insertBefore(gh, idioma || null);
    }
    var cta = el('a', 'nav-cta', '<span data-es>Descargar</span><span data-en>Download</span>');
    cta.href = enIndice ? '#descarga' : 'index.html#descarga'; n.appendChild(cta);
  }

  function luces() {
    var sel = '.cifra, .opcion:not(.no) > span, .resultado, .pasos-iso li, .versiones li, .seguro > div';
    [].forEach.call(document.querySelectorAll(sel), function (e) { e.classList.add('spot'); e.insertBefore(el('i', 'luz'), e.firstChild); e.firstChild.setAttribute('aria-hidden', 'true'); });
    if (!fino || quieto) return;
    document.addEventListener('pointermove', function (ev) {
      var s = ev.target.closest && ev.target.closest('.spot'); if (!s) return;
      var r = s.getBoundingClientRect(); s.style.setProperty('--sx', (ev.clientX - r.left) + 'px'); s.style.setProperty('--sy', (ev.clientY - r.top) + 'px');
    }, { passive: true });
  }

  function extras() {
    if (!quieto && !document.querySelector('.grano')) { var g = el('div', 'grano'); g.setAttribute('aria-hidden', 'true'); document.body.appendChild(g); }
    var a = el('button', 'arriba', '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg>');
    a.type = 'button'; a.setAttribute('aria-label', 'Volver arriba / Back to top'); document.body.appendChild(a);
    a.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: quieto ? 'auto' : 'smooth' }); });
    var pend = false;
    function mira() { pend = false; a.classList.toggle('ver', window.scrollY > window.innerHeight * 1.4); }
    window.addEventListener('scroll', function () { if (!pend) { pend = true; requestAnimationFrame(mira); } }, { passive: true }); mira();
  }

  function arranca() { menu(); luces(); extras(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', arranca); else arranca();
})();
