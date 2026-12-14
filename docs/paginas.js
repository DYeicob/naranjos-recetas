// NaranjOS · páginas de texto de la web (7z28): cabecera con la rodaja, índice que sigue la lectura, línea de tiempo en
// Novedades e Instalar, buscador y acordeón en Preguntas, y recuento por colores en Estado. Sin librerías.
(function () {
  'use strict';
  var quieto = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function $(s, d) { return (d || document).querySelector(s); }
  function $$(s, d) { return [].slice.call((d || document).querySelectorAll(s)); }
  function ingles() { return document.body.classList.contains('en'); }
  function t(es, en) { return ingles() ? en : es; }
  var main = $('main.texto'); if (!main) return;
  var pagina = (location.pathname.split('/').pop() || 'index.html').replace(/\.html$/, '').replace(/-en$/, '');
  document.body.classList.add('p-' + pagina);
  // el bloque de contenido que se ve ahora (cada página trae el español y el inglés)
  function visible() {
    var bloques = $$(':scope > [data-es], :scope > [data-en]', main).filter(function (b) { return b.offsetParent !== null; });
    return bloques.length ? bloques : [main];
  }
  function dentro(sel) { var r = []; visible().forEach(function (b) { r = r.concat($$(sel, b)); }); return r; }

  // ---------------------------------------------------------------- cabecera: título por palabras y la rodaja que gira al bajar
  $$('h1', main).forEach(function (h) {
    if (h.dataset.hecho) return; h.dataset.hecho = 1; h.classList.add('p-titulo');
    var nodos = [].slice.call(h.childNodes), i = 0;
    h.textContent = '';
    nodos.forEach(function (n) {
      if (n.nodeType === 3) n.textContent.split(/(\s+)/).forEach(function (w) {
        if (!w) return; if (/^\s+$/.test(w)) { h.appendChild(document.createTextNode(w)); return; }
        var s = document.createElement('span'); s.className = 'p-palabra'; s.style.setProperty('--i', i++); s.textContent = w; h.appendChild(s);
      }); else { n.classList && n.classList.add('p-palabra'); n.style && n.style.setProperty('--i', i++); h.appendChild(n); }
    });
  });
  var gajo = document.createElement('img');
  gajo.className = 'p-gajo'; gajo.src = 'img/rodaja-512.webp'; gajo.alt = ''; gajo.setAttribute('aria-hidden', 'true'); gajo.decoding = 'async';
  gajo.width = 512; gajo.height = 512;
  var deco = document.createElement('div'); deco.className = 'p-deco'; deco.setAttribute('aria-hidden', 'true'); deco.appendChild(gajo); document.body.appendChild(deco);
  requestAnimationFrame(function () { document.body.classList.add('p-listo'); });
  if (!quieto) document.addEventListener('naranjos:scroll', function () {
    var y = window.scrollY;
    gajo.style.transform = 'translate3d(0,' + (y * -.25).toFixed(1) + 'px,0) rotate(' + (y * .06).toFixed(2) + 'deg)';
    gajo.style.opacity = Math.max(0, .9 - y / 900).toFixed(3);
  });

  // ---------------------------------------------------------------- los h2 se subrayan al llegar
  if ('IntersectionObserver' in window && !quieto) {
    var vh2 = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('visto'); vh2.unobserve(e.target); } }); }, { rootMargin: '0px 0px -15% 0px' });
    $$('h2', main).forEach(function (h) { vh2.observe(h); });
  } else $$('h2', main).forEach(function (h) { h.classList.add('visto'); });

  // ---------------------------------------------------------------- índice lateral que sigue la lectura
  var indice = null, boton = null, espia = null;
  function hazIndice() {
    if (indice) { indice.remove(); boton.remove(); if (espia) espia.disconnect(); }
    var hs = dentro('h2').filter(function (h) { return h.id; });
    if (hs.length < 4 || pagina === 'novedades') { document.body.classList.remove('con-indice'); return; }
    document.body.classList.add('con-indice');
    indice = document.createElement('aside'); indice.className = 'p-indice'; indice.setAttribute('aria-label', t('Índice', 'Contents'));
    var html = '<b>' + t('En esta página', 'On this page') + '</b><ol>';
    hs.forEach(function (h) { html += '<li><a href="#' + h.id + '">' + h.textContent.replace(/^\s*\d+(\.\d+)*\.?\s*/, '') + '</a></li>'; });
    indice.innerHTML = html + '</ol><i class="p-indice-barra"><i></i></i>';
    document.body.appendChild(indice);
    boton = document.createElement('button'); boton.type = 'button'; boton.className = 'p-indice-boton';
    boton.setAttribute('aria-expanded', 'false'); boton.textContent = t('Índice', 'Contents');
    boton.addEventListener('click', function () { var a = indice.classList.toggle('abierto'); boton.setAttribute('aria-expanded', a); });
    document.body.appendChild(boton);
    $$('a', indice).forEach(function (a) { a.addEventListener('click', function () { indice.classList.remove('abierto'); boton.setAttribute('aria-expanded', 'false'); }); });
    var enlaces = $$('a', indice);
    espia = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        var i = hs.indexOf(e.target);
        enlaces.forEach(function (a, k) { a.classList.toggle('activo', k === i); a.classList.toggle('leido', k < i); });
        var act = enlaces[i]; if (act && indice.scrollHeight > indice.clientHeight) act.scrollIntoView({ block: 'nearest' });
      });
    }, { rootMargin: '-10% 0px -80% 0px' });
    hs.forEach(function (h) { espia.observe(h); });
  }
  document.addEventListener('naranjos:scroll', function () {
    if (!indice) return; var alto = document.documentElement.scrollHeight - window.innerHeight;
    indice.style.setProperty('--leido', alto > 0 ? (window.scrollY / alto).toFixed(4) : 0);
  });

  // ---------------------------------------------------------------- línea de tiempo (Novedades) y pasos (Instalar)
  var marcas = [], conLinea = false;
  function hazLinea() {
    marcas = pagina === 'novedades' ? dentro('h2') : pagina === 'instalar' ? $$('.paso', main).filter(function (p) { return p.offsetParent; }) : [];
    if (!marcas.length) return;
    main.classList.add('con-linea');
    marcas.forEach(function (m) { m.classList.add('p-hito'); });
    function linea() {
      var r = main.getBoundingClientRect(), p = (window.innerHeight * .55 - r.top) / Math.max(1, r.height);
      main.style.setProperty('--linea', Math.max(0, Math.min(1, p)).toFixed(4));
      marcas.forEach(function (m) { m.classList.toggle('pasado', m.getBoundingClientRect().top < window.innerHeight * .55); });
    }
    if (!conLinea) { conLinea = true; document.addEventListener('naranjos:scroll', linea); }
    linea();
  }

  // ---------------------------------------------------------------- Preguntas: buscador y acordeón
  function hazPreguntas() {
    if (pagina !== 'preguntas') return;
    visible().concat($$(':scope > [data-es], :scope > [data-en]', main)).filter(function (b, i, a) { return a.indexOf(b) === i; }).forEach(function (b) {
      $$('h3', b).forEach(function (h) {
        if (h.closest('details')) return;
        var d = document.createElement('details'); d.className = 'p-pregunta';
        var s = document.createElement('summary'); s.innerHTML = h.innerHTML; s.id = h.id;
        var cuerpo = document.createElement('div'); cuerpo.className = 'p-respuesta';
        var n = h.nextElementSibling;
        while (n && !/^H[23]$/.test(n.tagName)) { var sig = n.nextElementSibling; cuerpo.appendChild(n); n = sig; }
        d.appendChild(s); d.appendChild(cuerpo); h.replaceWith(d);
        s.addEventListener('click', function (e) {
          if (quieto) return; e.preventDefault();
          if (d.open) { var alto = cuerpo.scrollHeight; cuerpo.style.height = alto + 'px'; requestAnimationFrame(function () { d.classList.remove('abierta'); cuerpo.style.height = '0px'; });
            setTimeout(function () { d.open = false; cuerpo.style.height = ''; }, 320); }
          else { d.open = true; var h2 = cuerpo.scrollHeight; cuerpo.style.height = '0px'; requestAnimationFrame(function () { d.classList.add('abierta'); cuerpo.style.height = h2 + 'px'; });
            setTimeout(function () { cuerpo.style.height = ''; }, 340); }
        });
      });
      // buscador encima de la primera sección
      var h2 = $('h2', b); if (!h2 || $('.p-busca', b)) return;
      var es = b.hasAttribute('data-es');
      var caja = document.createElement('div'); caja.className = 'p-busca';
      caja.innerHTML = '<input type="search" placeholder="' + (es ? 'Busca una pregunta: wifi, Windows, impresora…' : 'Search a question: wifi, Windows, printer…') +
        '" aria-label="' + (es ? 'Buscar en las preguntas' : 'Search the questions') + '"><span class="p-busca-n" aria-live="polite"></span>';
      h2.before(caja);
      var inp = $('input', caja), n = $('.p-busca-n', caja);
      function quita(s) { return s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); }
      inp.addEventListener('input', function () {
        var q = quita(inp.value.trim()), vistos = 0;
        $$('details.p-pregunta', b).forEach(function (d) {
          var si = !q || quita(d.textContent).indexOf(q) >= 0; d.hidden = !si; if (si) vistos++;
          if (q && si && !d.open) { d.open = true; d.classList.add('abierta'); }
          if (!q) { d.open = false; d.classList.remove('abierta'); }
        });
        $$('h2', b).forEach(function (h) {
          var k = h.nextElementSibling, hay = false;
          while (k && k.tagName !== 'H2') { if (k.matches('details.p-pregunta') && !k.hidden) hay = true; k = k.nextElementSibling; }
          h.hidden = q && !hay;
        });
        n.textContent = q ? (vistos ? (es ? vistos + ' de ' : vistos + ' of ') + $$('details.p-pregunta', b).length : (es ? 'Nada. Prueba con otra palabra o mira el manual.' : 'Nothing found. Try another word or check the manual.')) : '';
      });
    });
  }

  // ---------------------------------------------------------------- Estado: colores y recuento
  function hazEstado() {
    if (pagina !== 'estado') return;
    $$(':scope > [data-es], :scope > [data-en]', main).forEach(function (b) {
      if ($('.p-recuento', b)) return;
      var tipos = [['funciona', /^(lo-que-funciona|what-works)/], ['sin-probar', /(probado|tested)/], ['falta', /(falta|missing)/]], cuenta = {};
      $$('h2', b).forEach(function (h) {
        var tipo = null; tipos.forEach(function (x) { if (!tipo && x[1].test(h.id)) tipo = x[0]; }); if (!tipo) return;
        h.classList.add('e-' + tipo);
        var k = h.nextElementSibling;
        while (k && k.tagName !== 'H2') { if (k.tagName === 'UL') { k.classList.add('e-lista', 'e-' + tipo); cuenta[tipo] = (cuenta[tipo] || 0) + k.children.length; } k = k.nextElementSibling; }
      });
      var es = b.hasAttribute('data-es'), r = document.createElement('div'); r.className = 'p-recuento';
      [['funciona', 'funciona', 'works'], ['sin-probar', 'sin probar', 'not tested'], ['falta', 'falta', 'missing']].forEach(function (x) {
        if (!cuenta[x[0]]) return;
        r.innerHTML += '<a href="#' + ($('h2.e-' + x[0], b) || {}).id + '" class="e-' + x[0] + '"><b data-n="' + cuenta[x[0]] + '">0</b><span>' + (es ? x[1] : x[2]) + '</span></a>';
      });
      var h2 = $('h2', b); if (h2) h2.before(r);
      // cuenta hacia arriba al verse
      var nums = $$('b[data-n]', r), hecho = false;
      function anima() {
        if (hecho) return; hecho = true; var t0 = performance.now();
        (function f(a) { var p = quieto ? 1 : Math.min(1, (a - t0) / 900), e = 1 - Math.pow(1 - p, 3);
          nums.forEach(function (n) { n.textContent = Math.round(n.getAttribute('data-n') * e); }); if (p < 1) requestAnimationFrame(f); })(t0);
      }
      if ('IntersectionObserver' in window) new IntersectionObserver(function (e, o) { if (e[0].isIntersecting) { anima(); o.disconnect(); } }).observe(r); else anima();
    });
  }

  hazPreguntas(); hazEstado(); hazIndice(); hazLinea();
  // al cambiar de idioma se rehace lo que depende del texto visible
  var idioma = ingles();
  new MutationObserver(function () { if (ingles() === idioma) return; idioma = ingles(); hazIndice(); hazLinea(); })
    .observe(document.body, { attributes: true, attributeFilter: ['class'] });
})();
