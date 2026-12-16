// NaranjOS · portada (7z28): rodaja que se despieza en 3D al bajar, visor del escritorio, terminal con zumo,
// cifras y selector de descarga. Sin librerías. Todo lo que se mueve solo se para si no se ve o si pides menos movimiento.
document.addEventListener('DOMContentLoaded', function () {
  'use strict';
  var raiz = document.documentElement;
  raiz.classList.add('js');
  var quieto = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var finoPuntero = window.matchMedia && window.matchMedia('(pointer: fine)').matches;
  function $(s, d) { return (d || document).querySelector(s); }
  function $$(s, d) { return [].slice.call((d || document).querySelectorAll(s)); }
  function ingles() { return document.body.classList.contains('en'); }
  function t(es, en) { return ingles() ? en : es; }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function acento() { return getComputedStyle(raiz).getPropertyValue('--acento').trim() || '#ff8700'; }

  // ------------------------------------------------------------------ entrada de la portada
  var heroe = $('.heroe');
  function listo() { heroe.classList.add('listo'); }
  if (document.fonts && document.fonts.ready) { document.fonts.ready.then(function () { requestAnimationFrame(listo); }); setTimeout(listo, 900); }
  else listo();

  // ------------------------------------------------------------------ rodaja: se despieza en 3D siguiendo el scroll
  (function () {
    var sec = $('#rodaja'), mundo = $('#r-mundo'), G = $('#r-gajos'); if (!sec || !mundo) return;
    var piel = $('.r-piel', mundo), blanco = $('.r-blanco', mundo), centro = $('.r-centro', mundo), sombra = $('.r-sombra');
    var semillas = $$('#r-semillas i'), capas = $$('#capas li'), puntos = $$('.r-puntos i');
    // los gajos se cortan por las membranas reales de la foto (ángulos medidos en la imagen)
    var CORTES = [0, 36, 73, 108.2, 142.8, 178.8, 215.2, 251.8, 287.8, 323], gajos = [];
    function pt(a, r) { return (50 + Math.cos(a) * r).toFixed(2) + '% ' + (50 + Math.sin(a) * r).toFixed(2) + '%'; }
    CORTES.forEach(function (c, i) {
      var a0 = c * Math.PI / 180, a1 = (i === CORTES.length - 1 ? 360 : CORTES[i + 1]) * Math.PI / 180;
      var p = [], k, n = 10, rin = 4.6, rout = 42.2;
      for (k = 0; k <= n; k++) p.push(pt(a0 + (a1 - a0) * k / n, rout));
      for (k = n; k >= 0; k--) p.push(pt(a0 + (a1 - a0) * k / n, rin));
      var g = document.createElement('div'); g.className = 'r-gajo'; g.style.clipPath = 'polygon(' + p.join(',') + ')';
      var m = (a0 + a1) / 2; G.appendChild(g); gajos.push({ el: g, dx: Math.cos(m), dy: Math.sin(m), i: i });
    });
    // semillas: x, y (en fracción del tamaño) y giro
    var SEM = [[.073, -.12, 64], [.122, -.05, 80], [.066, .1, 110], [-.09, -.06, 20], [-.03, .12, 160]];

    function lim(x) { return x < 0 ? 0 : x > 1 ? 1 : x; }
    function tramo(p, a, b) { return lim((p - a) / (b - a)); }
    function suave(x) { return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; }
    var ultimo = -1, ultimaCapa = -1, ultimoP = 0;
    var mesa = $('.r-mesa'), base = { rx: 0, rz: -18, esc: 1 }, cur = { x: 0, y: 0, sx: 0, sy: 0 }, curVivo = false;
    function aplica() {
      mundo.style.transform = 'rotateX(' + (base.rx + cur.sy * 7).toFixed(2) + 'deg) rotateY(' + (cur.sx * 9).toFixed(2) + 'deg) rotateZ(' + base.rz.toFixed(2) + 'deg) scale(' + base.esc.toFixed(3) + ')';
    }
    // el cursor inclina un poco la naranja (solo con ratón)
    if (finoPuntero && !quieto) {
      mesa.style.pointerEvents = 'auto';
      sec.addEventListener('pointermove', function (e) {
        var r = mesa.getBoundingClientRect(); cur.x = (e.clientX - r.left) / r.width - .5; cur.y = (e.clientY - r.top) / r.height - .5;
        if (!curVivo) { curVivo = true; requestAnimationFrame(sigue); }
      });
      sec.addEventListener('pointerleave', function () { cur.x = cur.y = 0; if (!curVivo) { curVivo = true; requestAnimationFrame(sigue); } });
    }
    function sigue() {
      cur.sx += (cur.x - cur.sx) * .1; cur.sy += (cur.y - cur.sy) * .1; aplica();
      if (Math.abs(cur.x - cur.sx) + Math.abs(cur.y - cur.sy) > .001) requestAnimationFrame(sigue); else curVivo = false;
    }
    // 0 → 490 cuando se separan los gajos
    function cuenta489() {
      $$('.r-num', sec).forEach(function (el) {
        var t0 = performance.now();
        (function f(a) { var q = Math.min(1, (a - t0) / 900); el.textContent = Math.round(490 * (1 - Math.pow(1 - q, 3))); if (q < 1) requestAnimationFrame(f); })(t0);
      });
    }
    // gotas de zumo, semillas y chispas en un lienzo encima (solo vive mientras hay partículas)
    var lz = $('#r-zumo'), gz = lz.getContext('2d'), gotas = [], zumoVivo = false, dprZ = Math.min(window.devicePixelRatio || 1, 2);
    function salpica(n, fuerza, tipo) {
      if (quieto) return;
      var W = lz.clientWidth, H = lz.clientHeight; lz.width = Math.round(W * dprZ); lz.height = Math.round(H * dprZ); gz.setTransform(dprZ, 0, 0, dprZ, 0, 0);
      var S = mundo.offsetWidth, cx = W / 2, cy = H / 2, aplana = Math.cos(base.rx * Math.PI / 180), col = getComputedStyle(document.documentElement);
      var c1 = col.getPropertyValue('--acento').trim(), c2 = col.getPropertyValue('--acento-cla').trim();
      for (var i = 0; i < n; i++) {
        var a = Math.random() * Math.PI * 2, r = tipo === 0 ? S * (.18 + Math.random() * .25) : tipo === 3 ? S * .5 : S * (.05 + Math.random() * .15);
        var v = (2 + Math.random() * 5) * fuerza;
        gotas.push({ x: cx + Math.cos(a) * r, y: cy + Math.sin(a) * r * aplana - (tipo === 1 || tipo === 2 ? S * .18 : 0),
          vx: Math.cos(a) * v, vy: Math.sin(a) * v * aplana - (tipo === 0 ? 3.5 : tipo === 2 ? 2.5 : 2) * fuerza * (.6 + Math.random()),
          t: 0, vida: 50 + Math.random() * 40, tam: tipo === 1 ? 2.5 + Math.random() * 2 : 1.2 + Math.random() * (tipo === 0 ? 3.8 : 2.2),
          c: tipo === 1 ? '#fff3dc' : tipo === 2 ? (Math.random() < .5 ? '#fffaf0' : c2) : (Math.random() < .6 ? c1 : c2), g: tipo === 2 ? .02 : .16, chispa: tipo === 2 });
      }
      if (!zumoVivo) { zumoVivo = true; requestAnimationFrame(zumo); }
    }
    function zumo() {
      var W = lz.clientWidth, H = lz.clientHeight; gz.clearRect(0, 0, W, H);
      for (var i = gotas.length - 1; i >= 0; i--) {
        var d = gotas[i]; d.t++; d.vy += d.g; d.vx *= .985; d.x += d.vx; d.y += d.vy;
        var vida = 1 - d.t / d.vida; if (vida <= 0) { gotas.splice(i, 1); continue; }
        gz.globalAlpha = Math.min(1, vida * 1.6); gz.fillStyle = d.c;
        if (d.chispa) { gz.shadowColor = d.c; gz.shadowBlur = 8; gz.fillRect(d.x - d.tam / 2, d.y - d.tam / 2, d.tam, d.tam); gz.shadowBlur = 0; continue; }
        var vel = Math.sqrt(d.vx * d.vx + d.vy * d.vy), ang = Math.atan2(d.vy, d.vx);
        gz.beginPath(); gz.ellipse(d.x, d.y, d.tam * (1 + vel * .12), d.tam, ang, 0, Math.PI * 2); gz.fill();
      }
      gz.globalAlpha = 1;
      if (gotas.length && !document.hidden) requestAnimationFrame(zumo); else { zumoVivo = false; gz.clearRect(0, 0, W, H); gotas.length = 0; }
    }

    function pinta(p) {
      if (Math.abs(p - ultimo) < .0004) return; ultimo = p;
      var S = mundo.offsetWidth;
      // al final todo vuelve a su sitio: la rodaja entera, otra vez plana
      var inc = suave(tramo(p, 0, .14)), rc = suave(tramo(p, .9, 1)), queda = 1 - rc;
      base.rx = 56 * inc * queda; base.rz = -18 + p * 70; base.esc = 1 - .1 * inc * queda; aplica();
      mundo.style.setProperty('--luz-ang', (120 + base.rz * 2).toFixed(1) + 'deg');
      mundo.style.setProperty('--luz', (.08 + .3 * inc * queda).toFixed(3));
      sombra.style.setProperty('--sy', (S * .18 * inc * queda).toFixed(1) + 'px'); sombra.style.setProperty('--sv', (1 - .55 * inc * queda).toFixed(3));
      sombra.style.setProperty('--ss', (1 + .15 * inc * queda).toFixed(3));
      function mezcla(o) { return (o + (1 - o) * rc).toFixed(3); }
      // 0 · la piel se levanta
      var a = suave(tramo(p, .1, .26)) * queda;
      piel.style.transform = 'translateZ(' + (S * .3 * a).toFixed(1) + 'px) scale(' + (1 + .07 * a).toFixed(3) + ')';
      piel.style.opacity = mezcla(1 - .7 * suave(tramo(p, .3, .4)));
      // 1 · la parte blanca
      var b = suave(tramo(p, .3, .44)) * queda;
      blanco.style.transform = 'translateZ(' + (S * .17 * b).toFixed(1) + 'px)';
      blanco.style.opacity = mezcla(1 - .65 * suave(tramo(p, .5, .58)));
      // 2 · los gajos se separan
      var c = suave(tramo(p, .46, .62)) * queda, go = mezcla(1 - .6 * suave(tramo(p, .78, .86)));
      gajos.forEach(function (g) {
        var d = S * .13 * c, z = S * (.05 + (g.i % 2) * .05) * c;
        g.el.style.transform = 'translate3d(' + (g.dx * d).toFixed(1) + 'px,' + (g.dy * d).toFixed(1) + 'px,' + z.toFixed(1) + 'px)';
        g.el.style.opacity = go;
      });
      // 3 · las semillas suben
      var s = suave(tramo(p, .6, .74)), sv = 1 - suave(tramo(p, .8, .88));
      semillas.forEach(function (e, i) {
        var q = SEM[i], z = S * (.1 + .26 * s + .05 * i * s);
        e.style.transform = 'translate3d(' + (q[0] * S * (1 + .6 * s)).toFixed(1) + 'px,' + (q[1] * S * (1 + .6 * s)).toFixed(1) + 'px,' + z.toFixed(1) + 'px) rotateZ(' + (q[2] + 90 * s).toFixed(1) + 'deg) rotateX(' + (-70 * s).toFixed(1) + 'deg)';
        e.style.opacity = (s * sv).toFixed(3);
      });
      // 4 · el centro sube y brilla; luego vuelve
      var n = suave(tramo(p, .78, .9)) * queda;
      centro.style.transform = 'translateZ(' + (S * .36 * n).toFixed(1) + 'px) scale(' + (1 + 1.2 * n).toFixed(3) + ')';
      centro.style.setProperty('--brillo', (n * .9 + .25 * rc).toFixed(3));
      // luz por detrás: crece mientras la naranja está abierta
      var abierta = Math.max(b, c * .9, n);
      mesa.style.setProperty('--halo', (.18 + .5 * abierta + .35 * Math.sin(rc * Math.PI)).toFixed(3));
      mesa.style.setProperty('--halo-esc', (1 + .25 * abierta + .2 * Math.sin(rc * Math.PI)).toFixed(3));
      // al llegar a cada paso (bajando), un gesto: zumo, semillas, chispas
      if (p > ultimoP + .0001) {
        if (ultimoP < .5 && p >= .5) salpica(90, .9, 0);
        if (ultimoP < .64 && p >= .64) salpica(26, .35, 1);
        if (ultimoP < .84 && p >= .84) salpica(60, .25, 2);
        if (ultimoP < .985 && p >= .985) salpica(70, 1.05, 3);
      }
      ultimoP = p;
      // textos y puntos
      var cap = Math.min(4, Math.floor(p * 5.0001));
      if (cap !== ultimaCapa) {
        if (cap === 2 && ultimaCapa < 2) cuenta489();
        ultimaCapa = cap; capas.forEach(function (l, i) { l.classList.toggle('activa', i === cap); });
      }
      puntos.forEach(function (e, i) { e.style.setProperty('--f', lim(p * 5 - i).toFixed(3)); });
    }
    if (quieto) { sec.classList.add('r-quieto'); pinta(.62); capas.forEach(function (l) { l.classList.add('activa'); }); return; }
    var pend = false, visible = true;
    function cuadro() {
      pend = false;
      var r = sec.getBoundingClientRect(), largo = r.height - window.innerHeight;
      pinta(lim(-r.top / Math.max(1, largo)));
    }
    function pide() { if (!pend && visible) { pend = true; requestAnimationFrame(cuadro); } }
    if ('IntersectionObserver' in window) new IntersectionObserver(function (e) { visible = e[0].isIntersecting; if (visible) pide(); }, { rootMargin: '200px 0px' }).observe(sec);
    window.addEventListener('scroll', pide, { passive: true });
    window.addEventListener('resize', function () { ultimo = -1; pide(); });
    cuadro();
  })();

  // ------------------------------------------------------------------ aparece al llegar: solo bloques grandes
  (function () {
    var cosas = $$('.cabeza, .escena, .tty, .config, .cifras, .pasos-iso');
    if (quieto || !('IntersectionObserver' in window)) return;
    cosas.forEach(function (c) { c.classList.add('aparece'); });
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('visto'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -12% 0px' });
    cosas.forEach(function (c) { io.observe(c); });
  })();

  // ------------------------------------------------------------------ visor del escritorio
  var monitor = $('#monitor'), mFondo = $('#m-fondo'), miniTerm = $('#mini-term'), video = $('#sp-video');
  var FONDOS = [['01', 'Pincelada', 'Brushstroke'], ['02', 'Órbita', 'Orbit'], ['03', 'Gajo', 'Segment'], ['04', 'Onda', 'Wave'],
    ['05', 'Tinta', 'Ink'], ['06', 'Topográfico', 'Topographic'], ['07', 'Huerto', 'Orchard'], ['08', 'Seda', 'Silk'],
    ['09', 'Atardecer en el huerto', 'Sunset in the orchard'], ['10', 'Velero al atardecer', 'Sailboat at sunset'], ['11', 'Cristal', 'Glass'],
    ['12', 'Montañas', 'Mountains'], ['13', 'Dunas', 'Dunes'], ['14', 'Ciudad de noche', 'City at night'], ['15', 'Cosmos', 'Cosmos'], ['16', 'Azahar (claro)', 'Azahar (light)']];
  var monitorVisible = false;

  function ponFondo(src) {
    if (mFondo.getAttribute('src') === src) return;
    mFondo.classList.add('cambia');
    setTimeout(function () { mFondo.onload = function () { mFondo.classList.remove('cambia'); }; mFondo.src = src; }, quieto ? 0 : 200);
  }

  // galería de fondos (como la de «naranjos fondo»)
  (function () {
    var gal = $('#galeria');
    FONDOS.forEach(function (f, i) {
      var b = document.createElement('button');
      b.type = 'button'; b.setAttribute('role', 'option'); b.setAttribute('aria-selected', 'false'); b.dataset.n = f[0];
      b.innerHTML = '<img loading="lazy" decoding="async" width="240" height="135" alt="" src="img/fondos/naranjos-' + f[0] + '-p.webp">' +
        '<span><span class="n">' + f[0] + '</span> · <span data-es>' + f[1] + '</span><span data-en>' + f[2] + '</span></span>';
      b.addEventListener('click', function () {
        $$('button', gal).forEach(function (x) { x.setAttribute('aria-selected', x === b ? 'true' : 'false'); });
        ponFondo('img/fondos/naranjos-' + f[0] + '.webp');
      });
      gal.appendChild(b);
    });
  })();

  // vistas
  var vistas = $$('.vistas [role=tab]');
  function ponVista(v, foco) {
    vistas.forEach(function (b) { var si = b.getAttribute('data-vista') === v; b.setAttribute('aria-selected', si); b.tabIndex = si ? 0 : -1; if (si && foco) b.focus(); });
    monitor.setAttribute('data-vista', v);
    if (v === 'lanzador') escribeLanzador();
    controlaVideo();
  }
  vistas.forEach(function (b, i) {
    b.tabIndex = i ? -1 : 0;
    b.addEventListener('click', function () { ponVista(b.getAttribute('data-vista')); });
    b.addEventListener('keydown', function (e) {
      var k = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0; if (!k) return;
      e.preventDefault(); ponVista(vistas[(i + k + vistas.length) % vistas.length].getAttribute('data-vista'), true);
    });
  });

  // lanzador: escribe «term» cada vez que se abre
  var lTexto = $('.l-texto'), lTimer;
  function escribeLanzador() {
    clearTimeout(lTimer); var palabra = 'term', i = 0; lTexto.textContent = '';
    (function letra() { if (i < palabra.length) { lTexto.textContent += palabra[i++]; lTimer = setTimeout(letra, quieto ? 0 : 140); } })();
  }

  // salvapantallas: solo se reproduce si está a la vista
  var spBotones = $$('.sp-elige button');
  function controlaVideo() {
    if (!video) return;
    var toca = monitor.getAttribute('data-vista') === 'salvapantallas' && monitorVisible && !document.hidden && !quieto;
    if (toca) { var p = video.play(); if (p && p.catch) p.catch(function () {}); } else video.pause();
  }
  spBotones.forEach(function (b) {
    b.addEventListener('click', function () {
      var n = b.getAttribute('data-sp');
      spBotones.forEach(function (x) { x.setAttribute('aria-checked', x === b); });
      video.poster = 'img/salvapantallas/' + n + '.webp';
      video.innerHTML = '<source src="img/salvapantallas/' + n + '.mp4" type="video/mp4">'; video.load(); controlaVideo();
    });
  });
  document.addEventListener('visibilitychange', controlaVideo);

  // inclinación con el cursor y reflejo
  if (finoPuntero && !quieto) {
    var escena = $('#escena'), pendT = false, ex = 0, ey = 0;
    escena.addEventListener('pointermove', function (e) {
      var r = monitor.getBoundingClientRect(); ex = (e.clientX - r.left) / r.width; ey = (e.clientY - r.top) / r.height;
      if (!pendT) { pendT = true; requestAnimationFrame(function () {
        pendT = false; monitor.classList.add('sigue');
        monitor.style.setProperty('--ry', ((ex - .5) * 7).toFixed(2) + 'deg'); monitor.style.setProperty('--rx', ((.5 - ey) * 5).toFixed(2) + 'deg');
        monitor.style.setProperty('--bx', (ex * 100).toFixed(1) + '%'); monitor.style.setProperty('--by', (ey * 100).toFixed(1) + '%');
      }); }
    });
    escena.addEventListener('pointerleave', function () { monitor.classList.remove('sigue'); monitor.style.setProperty('--rx', '0deg'); monitor.style.setProperty('--ry', '0deg'); });
  }

  // reloj de la barra
  (function () { var r = $('#reloj'); function hora() { var d = new Date(); r.textContent = ('0' + d.getHours()).slice(-2) + ':' + ('0' + d.getMinutes()).slice(-2); }
    hora(); setInterval(hora, 30000); })();

  // terminal pequeña del monitor: escribe sola mientras se ve
  var cola = [], escribiendo = false;
  function mini(html, clase) {
    var d = document.createElement('div'); if (clase) d.className = clase; d.innerHTML = html; miniTerm.appendChild(d);
    while (miniTerm.children.length > 14) miniTerm.removeChild(miniTerm.firstChild); return d;
  }
  function orden(texto, resp) { cola.push([texto, resp || []]); if (!escribiendo) siguiente(); }
  function siguiente() {
    var o = cola.shift(); if (!o) { escribiendo = false; return; }
    escribiendo = true;
    var d = mini('<span class="pr">❯</span> <span class="o"></span><span class="cursor"></span>'), o2 = $('.o', d), i = 0;
    (function letra() {
      if (i < o[0].length && !quieto) { o2.textContent += o[0][i++]; setTimeout(letra, 30 + Math.random() * 45); return; }
      o2.textContent = o[0]; var c = $('.cursor', d); if (c) c.remove();
      var k = 0; (function resp() { if (k < o[1].length) { mini(o[1][k++], 'r'); setTimeout(resp, quieto ? 0 : 140); return; } setTimeout(siguiente, quieto ? 0 : 650); })();
    })();
  }
  function guionMini() {
    orden('zumo busca hypr', ['<span class="ac">naranjos-core/hyprland</span> 0.57.2', '    ' + t('Compositor Wayland en mosaico', 'Tiling Wayland compositor')]);
    orden('fotos lista', ['  41  ' + t('antes de actualizar', 'before update'), '  42  ' + t('antes de actualizar', 'before update')]);
    orden('zumo actualiza', ['<span class="ok">✔</span> ' + t('foto 43 hecha', 'snapshot 43 taken'), '<span class="ok">✔</span> ' + t('todo al día', 'all up to date')]);
  }
  if ('IntersectionObserver' in window) {
    var yaMini = false;
    new IntersectionObserver(function (es) {
      monitorVisible = es[0].isIntersecting; controlaVideo();
      if (monitorVisible && !yaMini) { yaMini = true; guionMini(); }
    }, { threshold: .25 }).observe(monitor);
  } else { monitorVisible = true; guionMini(); }

  // ------------------------------------------------------------------ temas cítricos
  var NOMBRES = { naranja: ['Naranja', 'Orange'], sanguina: ['Sanguina', 'Blood orange'], lima: ['Lima', 'Lime'],
                  pomelo: ['Pomelo', 'Grapefruit'], limon: ['Limón', 'Lemon'], brisa: ['Brisa', 'Breeze'] };
  var citricos = $$('.citricos button');
  citricos.forEach(function (b) { var c = b.getAttribute('data-c').split(','); b.style.setProperty('--c1', c[0]); b.style.setProperty('--c2', c[1]); b.style.setProperty('--c3', c[2]); });
  function ponTema(tema, eco) {
    var b = citricos.filter(function (x) { return x.getAttribute('data-tema') === tema; })[0]; if (!b) return false;
    var c = b.getAttribute('data-c').split(',');
    citricos.forEach(function (x) { x.setAttribute('aria-checked', x === b ? 'true' : 'false'); x.tabIndex = x === b ? 0 : -1; });
    raiz.style.setProperty('--acento-osc', c[0]); raiz.style.setProperty('--acento', c[1]); raiz.style.setProperty('--acento-cla', c[2]);
    ponFondo('img/fondo-' + tema + '.webp');
    $$('#galeria button').forEach(function (x) { x.setAttribute('aria-selected', 'false'); });
    if (window.naranjosZumo) window.naranjosZumo.colores(c[0], c[1], c[2]);
    // (7z30) la fruta del logo toma el color del tema (el logo del menú y la pestaña se quedan naranja: es la marca)
    var sufijo = tema === 'naranja' ? '' : '-' + tema;
    if (window.naranjosZumo && window.naranjosZumo.logo) window.naranjosZumo.logo('img/logo-512' + sufijo + '.webp');
    var plano = $('.logo-plano'); if (plano) plano.src = 'img/logo-512' + sufijo + '.webp';
    var barra = $('.m-barra img'); if (barra) barra.src = 'img/logo-64' + sufijo + '.png';
    if (window.naranjosPulpa) window.naranjosPulpa();
    try { localStorage.setItem('naranjos-tema', tema); } catch (e) {}
    if (eco) orden('naranjos-tema pon ' + tema, ['<span class="ok">✔</span> ' + t('Tema ', 'Theme ') + NOMBRES[tema][ingles() ? 1 : 0]]);
    return true;
  }
  citricos.forEach(function (b, i) {
    b.addEventListener('click', function () { ponTema(b.getAttribute('data-tema'), true); });
    b.addEventListener('keydown', function (e) {
      var k = e.key === 'ArrowRight' || e.key === 'ArrowDown' ? 1 : e.key === 'ArrowLeft' || e.key === 'ArrowUp' ? -1 : 0; if (!k) return;
      e.preventDefault(); var n = citricos[(i + k + citricos.length) % citricos.length]; ponTema(n.getAttribute('data-tema'), true); n.focus();
    });
  });
  (function () { var g = null; try { g = localStorage.getItem('naranjos-tema'); } catch (e) {} if (g && NOMBRES[g]) ponTema(g, false); })();

  // ------------------------------------------------------------------ terminal interactiva
  (function () {
    var salida = $('#tty-salida'), entrada = $('#tty-entrada'), form = $('#tty-form');
    var catalogo = null, pidiendo = null, historial = [], hPos = 0, ocupada = false;
    var ORDENES = ['ayuda', 'help', 'zumo busca ', 'zumo info ', 'zumo instala ', 'zumo actualiza', 'zumo version', 'fotos lista',
      'naranjos-tema pon ', 'naranjos-tema lista', 'naranjos-salvapantallas lista', 'fetch', 'uname -a', 'whoami', 'ls', 'pwd', 'date', 'clear', 'historial'];

    function linea(html, clase) { var d = document.createElement('div'); if (clase) d.className = clase; d.innerHTML = html; salida.appendChild(d); salida.scrollTop = salida.scrollHeight; return d; }
    function lineas(arr, clase) { arr.forEach(function (l) { linea(l, clase); }); }
    function carga() {
      if (catalogo) return Promise.resolve(catalogo);
      if (!pidiendo) pidiendo = fetch('catalogo.json').then(function (r) { return r.json(); }).then(function (d) { catalogo = d; return d; })
        .catch(function () { pidiendo = null; throw new Error('sin catálogo'); });
      return pidiendo;
    }
    function paquete(n) { for (var i = 0; i < catalogo.length; i++) if (catalogo[i][0] === n) return catalogo[i]; return null; }
    function nota() { return '<span class="r">' + t('(simulación: en tu navegador no se instala nada)', '(simulation: nothing is installed in your browser)') + '</span>'; }

    function bienvenida() {
      lineas(['<span class="ac">NaranjOS 0.1 «Semilla»</span> · ' + t('terminal de demostración', 'demo terminal'),
        t('Escribe <span class="ac">ayuda</span> para ver qué puedes probar. Tab completa, ↑ recupera.', 'Type <span class="ac">help</span> to see what you can try. Tab completes, ↑ recalls.'), '']);
    }

    var CMD = {
      ayuda: function () {
        lineas([t('Órdenes que entiende esta terminal:', 'Commands this terminal understands:'),
          '  <span class="ac">zumo busca</span> &lt;' + t('texto', 'text') + '&gt;     ' + t('buscar en los 490 paquetes del repositorio', 'search the 490 packages in the repository'),
          '  <span class="ac">zumo info</span> &lt;' + t('paquete', 'package') + '&gt;   ' + t('versión y descripción', 'version and description'),
          '  <span class="ac">zumo instala</span> &lt;' + t('paquete', 'package') + '&gt;', '  <span class="ac">zumo actualiza</span>          ' + t('foto del sistema y actualizar', 'snapshot and update'),
          '  <span class="ac">fotos lista</span>             ' + t('fotos para volver atrás', 'snapshots to go back'),
          '  <span class="ac">naranjos-tema pon</span> &lt;' + t('tema', 'theme') + '&gt;  ' + t('cambia el color de esta web', 'changes the colour of this site'),
          '  <span class="ac">naranjos-salvapantallas lista</span>', '  <span class="ac">fetch</span>, uname -a, ls, whoami, date, clear']);
      },
      help: function (a) { CMD.ayuda(a); },
      clear: function () { salida.innerHTML = ''; }, limpia: function () { salida.innerHTML = ''; },
      whoami: function () { linea('yeicob'); },
      pwd: function () { linea('/home/yeicob'); },
      ls: function () { linea('<span class="ac">Descargas  Documentos  Imágenes  Música  Vídeos</span>  notas.md'); },
      date: function () { linea(new Date().toLocaleString(ingles() ? 'en-GB' : 'es-ES', { dateStyle: 'full', timeStyle: 'short' })); },
      historial: function () { historial.forEach(function (h, i) { linea('  ' + (i + 1) + '  ' + esc(h)); }); },
      history: function () { CMD.historial(); },
      echo: function (a) { linea(esc(a.join(' '))); },
      uname: function (a) { linea(a[0] === '-a' ? 'Linux naranjos 7.3.5-naranjos #1 SMP PREEMPT_DYNAMIC x86_64 GNU/Linux' : 'Linux'); },
      sudo: function () { linea(t('[sudo] aquí no hace falta: todo es una simulación.', '[sudo] not needed here: this is all a simulation.'), 'r'); },
      exit: function () { linea(t('No hay a dónde salir: sigue bajando para descargar NaranjOS.', 'Nowhere to exit to: keep scrolling to download NaranjOS.'), 'r'); },
      fetch: function () {
        var tema = (citricos.filter(function (b) { return b.getAttribute('aria-checked') === 'true'; })[0] || citricos[0]).getAttribute('data-tema');
        var arte = ['      <span class="ok">▄▄</span>      ', '   <span class="ac">▄████▄</span>   ', '  <span class="ac">████████</span>  ', '  <span class="ac">████████</span>  ', '   <span class="ac">▀████▀</span>   ', '            '];
        var info = ['<span class="ac">yeicob</span>@<span class="ac">naranjos</span>', 'OS      NaranjOS 0.1 «Semilla» x86_64', 'Kernel  7.3.5-naranjos',
          'WM      Hyprland 0.57.2', t('Paquetes 490 (zumo)', 'Packages 490 (zumo)'), 'Shell   zsh 5.9.2 · foot 1.28.0', t('Tema    ', 'Theme   ') + NOMBRES[tema][ingles() ? 1 : 0]];
        for (var i = 0; i < info.length; i++) linea((arte[i] || '            ') + '  ' + info[i]);
      },
      fastfetch: function () { CMD.fetch(); }, neofetch: function () { CMD.fetch(); },
      fotos: function (a) {
        if (a[0] && a[0] !== 'lista') { linea(t('uso: fotos lista', 'usage: fotos lista'), 'r'); return; }
        var hoy = new Date(), f = function (d) { var x = new Date(hoy - d * 864e5); return x.toISOString().slice(0, 10); };
        lineas(['<span class="tabla">  n  ' + t('fecha       motivo', 'date        reason') + '</span>',
          '  41 ' + f(9) + '  ' + t('antes de actualizar', 'before update'), '  42 ' + f(3) + '  ' + t('antes de actualizar', 'before update'),
          '  43 ' + f(0) + '  ' + t('probar el tema Lima', 'trying the Lime theme'),
          '<span class="r">' + t('Para volver a una: sudo fotos vuelve 42 (o desde el menú de arranque).', 'To go back to one: sudo fotos vuelve 42 (or from the boot menu).') + '</span>']);
      },
      'naranjos-tema': function (a) {
        if (a[0] === 'lista' || !a[0]) { linea(Object.keys(NOMBRES).join('  ')); return; }
        if (a[0] === 'pon' && a[1] && ponTema(a[1].toLowerCase().replace('ó', 'o'), false)) {
          linea('<span class="ok">✔</span> ' + t('Tema ', 'Theme ') + NOMBRES[a[1].toLowerCase().replace('ó', 'o')][ingles() ? 1 : 0] + t(' (mira la web)', ' (look at the site)'));
          return;
        }
        linea(t('naranjos-tema: no existe ese tema. Prueba: ', 'naranjos-tema: no such theme. Try: ') + Object.keys(NOMBRES).join(', '), 'mal');
      },
      'naranjos-salvapantallas': function () {
        lineas(['● aleatorio', '  huerto — ' + t('Huerto con luciérnagas', 'Orchard with fireflies'), '  mar — ' + t('Mar y velero', 'Sea and sailboat'),
          '  seda — ' + t('Seda naranja', 'Orange silk'), '  terminal — ' + t('Letrero NaranjOS', 'NaranjOS sign'), '  no']);
      },
      zumo: function (a) {
        var sub = a[0], arg = a.slice(1).join(' ').trim();
        if (sub === 'version' || sub === '--version') { linea('zumo 0.4.0 (pacman 7.1.0)'); return Promise.resolve(); }
        if (sub === 'actualiza' || sub === 'update') {
          return paso([['==> ' + t('Refrescando la lista de paquetes…', 'Refreshing the package list…'), 500],
            ['<span class="ok">✔</span> ' + t('Foto 44: antes de actualizar', 'Snapshot 44: before update'), 600],
            ['<span class="ok">✔</span> ' + t('Todo al día.', 'All up to date.'), 0]]).then(function () { linea(nota()); });
        }
        if (['busca', 'search', 'info', 'instala', 'install'].indexOf(sub) < 0) {
          lineas([t('uso: zumo busca|info|instala|actualiza|version', 'usage: zumo busca|info|instala|actualiza|version')], 'r'); return Promise.resolve();
        }
        if (!arg) { linea(t('Dime qué: zumo ' + sub + ' <nombre>', 'Tell me what: zumo ' + sub + ' <name>'), 'mal'); return Promise.resolve(); }
        return carga().then(function () {
          if (sub === 'busca' || sub === 'search') {
            var q = arg.toLowerCase(), r = catalogo.filter(function (p) { return p[0].indexOf(q) >= 0 || p[2].toLowerCase().indexOf(q) >= 0; });
            if (!r.length) { linea(t('Nada con «' + esc(arg) + '» en el repositorio. En tu equipo, zumo lo buscaría también en Flathub.', 'Nothing matching “' + esc(arg) + '” in the repository. On your computer, zumo would also search Flathub.'), 'r'); return; }
            linea('==> ' + t('En el repositorio de NaranjOS:', 'In the NaranjOS repository:'));
            r.slice(0, 10).forEach(function (p) { linea('<span class="pkg">naranjos-core/' + esc(p[0]) + '</span> ' + esc(p[1])); linea('    ' + esc(p[2]), 'r'); });
            if (r.length > 10) linea(t('… y ' + (r.length - 10) + ' más', '… and ' + (r.length - 10) + ' more'), 'r');
            return;
          }
          var p = paquete(arg.split(' ')[0].toLowerCase());
          if (!p) { linea(t('«' + esc(arg) + '» no está en el repositorio. Prueba: zumo busca ' + esc(arg), '“' + esc(arg) + '” is not in the repository. Try: zumo busca ' + esc(arg)), 'mal'); return; }
          if (sub === 'info') {
            lineas([t('Nombre       : ', 'Name         : ') + '<span class="pkg">' + esc(p[0]) + '</span>', t('Versión      : ', 'Version      : ') + esc(p[1]),
              t('Descripción  : ', 'Description  : ') + esc(p[2]), t('Repositorio  : naranjos-core', 'Repository   : naranjos-core'),
              t('Firmado por  : NaranjOS Packager (Yeicob)', 'Signed by    : NaranjOS Packager (Yeicob)')]);
            return;
          }
          return paso([['==> ' + t('Instalando ', 'Installing ') + '<span class="pkg">' + esc(p[0]) + '</span> ' + esc(p[1]), 200]]).then(barra).then(function () {
            linea('<span class="ok">✔</span> ' + esc(p[0]) + t(' instalado', ' installed')); linea(nota());
          });
        }).catch(function () { linea(t('No pude cargar el catálogo. Mira tu conexión y vuelve a probar.', 'Could not load the catalogue. Check your connection and try again.'), 'mal'); });
      }
    };
    function paso(lista) {
      return lista.reduce(function (pr, l) { return pr.then(function () { linea(l[0]); return espera(quieto ? 0 : l[1]); }); }, Promise.resolve());
    }
    function espera(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }
    function barra() {
      var d = linea(''), n = 0;
      return new Promise(function (fin) {
        (function avanza() {
          n = Math.min(100, n + (quieto ? 100 : 4 + Math.random() * 10));
          var llenos = Math.round(n / 100 * 24);
          d.innerHTML = '<span class="barra-p">' + '█'.repeat(llenos) + '░'.repeat(24 - llenos) + '</span> ' + Math.round(n) + '%';
          salida.scrollTop = salida.scrollHeight;
          if (n < 100) setTimeout(avanza, 55); else fin();
        })();
      });
    }
    function ejecuta(texto) {
      texto = texto.trim();
      linea('<span class="pr">❯</span> <span class="eco">' + esc(texto) + '</span>');
      if (!texto) return Promise.resolve();
      historial.push(texto); hPos = historial.length;
      var partes = texto.split(/\s+/), nombre = partes[0].toLowerCase();
      if (nombre === 'sudo' && partes.length > 1 && CMD[partes[1]]) { partes.shift(); nombre = partes[0]; }
      var f = CMD[nombre];
      if (!f) { linea('zsh: ' + t('orden no encontrada: ', 'command not found: ') + esc(partes[0]), 'mal'); return Promise.resolve(); }
      var r = f(partes.slice(1));
      return (r && r.then) ? r : Promise.resolve();
    }
    function lanza(texto) {
      if (ocupada) return;
      ocupada = true; entrada.disabled = true;
      ejecuta(texto).then(function () { ocupada = false; entrada.disabled = false; entrada.value = ''; if (finoPuntero) entrada.focus({ preventScroll: true }); });
    }
    form.addEventListener('submit', function (e) { e.preventDefault(); lanza(entrada.value); });
    entrada.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowUp' && historial.length) { e.preventDefault(); hPos = Math.max(0, hPos - 1); entrada.value = historial[hPos]; }
      else if (e.key === 'ArrowDown' && historial.length) { e.preventDefault(); hPos = Math.min(historial.length, hPos + 1); entrada.value = historial[hPos] || ''; }
      else if (e.key === 'Tab') {
        var v = entrada.value, cand = ORDENES.filter(function (o) { return o.indexOf(v) === 0 && v; });
        if (!cand.length && catalogo && /^zumo (info|instala|busca) \S*$/.test(v)) {
          var base = v.replace(/\S*$/, ''), pre = v.split(' ').pop();
          cand = catalogo.filter(function (p) { return p[0].indexOf(pre) === 0; }).map(function (p) { return base + p[0]; });
        }
        if (cand.length) { e.preventDefault(); entrada.value = cand.length === 1 ? cand[0] : comun(cand); if (cand.length > 1) linea(cand.slice(0, 12).map(function (c) { return esc(c.split(' ').pop()); }).join('  '), 'r'); }
      }
      else if (e.key === 'l' && e.ctrlKey) { e.preventDefault(); salida.innerHTML = ''; }
    });
    function comun(l) { var p = l[0]; l.forEach(function (s) { while (s.indexOf(p) !== 0) p = p.slice(0, -1); }); return p; }
    $$('#sugerencias button').forEach(function (b) { b.addEventListener('click', function () { lanza(b.getAttribute('data-orden')); }); });
    $('#tty').addEventListener('click', function (e) { if (!window.getSelection().toString() && e.target.tagName !== 'BUTTON') entrada.focus({ preventScroll: true }); });
    bienvenida();
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es, o) { if (es[0].isIntersecting) { carga().catch(function () {}); o.disconnect(); } }, { rootMargin: '400px' }).observe($('#tty'));
  })();

  // ------------------------------------------------------------------ cifras: pestañas y recuento
  (function () {
    // Medidas reales del portátil del autor; null = aún sin medir (la tarjeta lo dice).
    var MEDIDAS = { ram: null, arranque: 11.2 };   // arranque: systemd-analyze del 14/12/2026 (11,176 s)
    $$('[data-medida]').forEach(function (c) {
      var v = MEDIDAS[c.getAttribute('data-medida')];
      if (v == null) c.classList.add('sin-medir'); else { $('.num', c).setAttribute('data-n', v); if (v % 1) $('.num', c).setAttribute('data-dec', '1'); }
    });
    var tabs = $$('.pestanas [role=tab]');
    function abre(b, foco) {
      tabs.forEach(function (x) { var si = x === b; x.setAttribute('aria-selected', si); x.tabIndex = si ? 0 : -1; $('#' + x.getAttribute('aria-controls')).hidden = !si; });
      if (foco) b.focus(); cuenta($('#' + b.getAttribute('aria-controls')));
    }
    tabs.forEach(function (b, i) {
      b.tabIndex = i ? -1 : 0;
      b.addEventListener('click', function () { abre(b); });
      b.addEventListener('keydown', function (e) {
        var k = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0; if (!k) return;
        e.preventDefault(); abre(tabs[(i + k + tabs.length) % tabs.length], true);
      });
    });
    function cuenta(panel) {
      $$('.num[data-n]', panel).forEach(function (n) {
        var fin = parseFloat(n.getAttribute('data-n')); if (isNaN(fin) || n.dataset.hecho) return;
        n.dataset.hecho = 1; var dec = +(n.getAttribute('data-dec') || 0), v = $('.valor', n), t0 = performance.now(), dur = quieto ? 0 : 1200;
        (function f(ahora) {
          var p = dur ? Math.min(1, (ahora - t0) / dur) : 1, e = 1 - Math.pow(1 - p, 3);
          v.textContent = (fin * e).toLocaleString(ingles() ? 'en-GB' : 'es-ES', { minimumFractionDigits: dec, maximumFractionDigits: dec });
          if (p < 1) requestAnimationFrame(f);
        })(t0);
      });
    }
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es, o) {
      if (es[0].isIntersecting) { cuenta($('.panel:not([hidden])')); o.disconnect(); }
    }, { threshold: .3 }).observe($('#datos'));
    else cuenta(document);
  })();

  // ------------------------------------------------------------------ descarga
  (function () {
    var res = $('#resultado');
    $$('input[name=via]').forEach(function (r) { r.addEventListener('change', function () { res.classList.toggle('solo-sumas', r.value === 'sumas' && r.checked); }); });
    $$('.copia').forEach(function (b) {
      b.addEventListener('click', function () {
        var texto = $('#' + b.getAttribute('data-copia')).textContent.trim();
        function hecho() { b.classList.add('hecho'); var o = b.innerHTML; b.innerHTML = '<span data-es>Copiado</span><span data-en>Copied</span>';
          setTimeout(function () { b.classList.remove('hecho'); b.innerHTML = o; }, 1600); }
        if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(texto).then(hecho, viejo); else viejo();
        function viejo() { var a = document.createElement('textarea'); a.value = texto; a.setAttribute('readonly', ''); a.style.position = 'fixed'; a.style.opacity = 0;
          document.body.appendChild(a); a.select(); try { document.execCommand('copy'); hecho(); } catch (e) {} a.remove(); }
      });
    });
  })();
});
