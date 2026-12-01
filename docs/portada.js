// NaranjOS · portada: temas cítricos, terminal de muestra, pantalla 3D que se endereza al bajar
(function () {
  'use strict';
  var quieto = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var raiz = document.documentElement;
  var fondo = document.getElementById('fondo');
  var term = document.getElementById('terminal');
  var botones = [].slice.call(document.querySelectorAll('.citricos button'));
  var NOMBRES = { naranja: ['Naranja', 'Orange'], sanguina: ['Sanguina', 'Blood orange'], lima: ['Lima', 'Lime'],
                  pomelo: ['Pomelo', 'Grapefruit'], limon: ['Limón', 'Lemon'], brisa: ['Brisa', 'Breeze'] };
  function ingles() { return document.body.classList.contains('en'); }

  // ---- terminal
  function linea(html, clase) {
    var d = document.createElement('div'); if (clase) d.className = clase; d.innerHTML = html; term.appendChild(d);
    while (term.children.length > 9) term.removeChild(term.firstChild);
    return d;
  }
  var cola = [], escribiendo = false;
  function orden(texto, respuestas) { cola.push([texto, respuestas || []]); if (!escribiendo) siguiente(); }
  function siguiente() {
    var o = cola.shift(); if (!o) { escribiendo = false; return; }
    escribiendo = true;
    var d = linea('<span class="pr">❯</span> <span class="o"></span><span class="cursor"></span>');
    var o2 = d.querySelector('.o'), i = 0;
    (function letra() {
      if (i < o[0].length && !quieto) { o2.textContent += o[0][i++]; setTimeout(letra, 28 + Math.random() * 40); return; }
      o2.textContent = o[0]; var c = d.querySelector('.cursor'); if (c) c.remove();
      var k = 0;
      (function resp() {
        if (k < o[1].length) { linea(o[1][k++], 'r'); setTimeout(resp, quieto ? 0 : 160); return; }
        setTimeout(siguiente, quieto ? 0 : 500);
      })();
    })();
  }

  // ---- temas
  function ponTema(t, desdeBoton) {
    var b = botones.filter(function (x) { return x.getAttribute('data-tema') === t; })[0] || botones[0];
    t = b.getAttribute('data-tema');
    var c = b.getAttribute('data-c').split(',');
    botones.forEach(function (x) { x.setAttribute('aria-checked', x === b ? 'true' : 'false'); x.tabIndex = x === b ? 0 : -1; });
    raiz.style.setProperty('--acento', c[1]); raiz.style.setProperty('--acento-osc', c[0]); raiz.style.setProperty('--acento-cla', c[2]);
    if (fondo) {
      var nuevo = 'img/fondo-' + t + '.webp';
      if (fondo.getAttribute('src') !== nuevo) {
        fondo.classList.add('cambia');
        setTimeout(function () { fondo.src = nuevo; fondo.onload = function () { fondo.classList.remove('cambia'); }; }, quieto ? 0 : 220);
      }
    }
    if (window.naranjosZumo) window.naranjosZumo.colores(c[0], c[1], c[2]);
    try { localStorage.setItem('naranjos-tema', t); } catch (e) {}
    if (desdeBoton && term) {
      var n = NOMBRES[t][ingles() ? 1 : 0];
      orden('naranjos-tema pon ' + t, ['<span class="ok">✔</span> ' + (ingles() ? 'Theme ' : 'Tema ') + n]);
    }
  }
  botones.forEach(function (b, i) {
    b.addEventListener('click', function () { ponTema(b.getAttribute('data-tema'), true); });
    b.addEventListener('keydown', function (e) {
      var d = e.key === 'ArrowRight' || e.key === 'ArrowDown' ? 1 : e.key === 'ArrowLeft' || e.key === 'ArrowUp' ? -1 : 0;
      if (!d) return; e.preventDefault();
      var x = botones[(i + d + botones.length) % botones.length]; x.focus(); ponTema(x.getAttribute('data-tema'), true);
    });
  });
  var guardado = null; try { guardado = localStorage.getItem('naranjos-tema'); } catch (e) {}
  ponTema(guardado || 'naranja', false);

  // ---- la terminal empieza a escribir cuando se ve
  var empezada = false;
  function empieza() {
    if (empezada || !term) return; empezada = true;
    var en = ingles();
    orden('zumo actualiza', ['<span class="ok">✔</span> ' + (en ? 'snapshot 41 taken' : 'foto 41 hecha'),
                             '<span class="ok">✔</span> ' + (en ? '12 packages updated' : '12 paquetes al día')]);
    orden('fotos', [en ? '41  before update · now' : '41  antes de actualizar · ahora',
                    en ? '40  before update · 3 days ago' : '40  antes de actualizar · hace 3 días']);
  }
  if ('IntersectionObserver' in window && term) {
    new IntersectionObserver(function (e) { if (e[0].isIntersecting) empieza(); }, { threshold: 0.4 }).observe(term);
  } else empieza();

  // ---- reloj de la barra
  var reloj = document.getElementById('reloj');
  function hora() { var d = new Date(); if (reloj) reloj.textContent = ('0' + d.getHours()).slice(-2) + ':' + ('0' + d.getMinutes()).slice(-2); }
  hora(); setInterval(hora, 20000);

  // ---- la pantalla se endereza al bajar
  var pantalla = document.getElementById('pantalla');
  if (pantalla && !quieto) {
    var pendiente = false;
    function inclina() {
      pendiente = false;
      var r = pantalla.parentNode.getBoundingClientRect(), vh = window.innerHeight;
      var p = Math.min(1, Math.max(0, (vh - r.top) / (vh * 0.75)));
      var e = 1 - Math.pow(1 - p, 3);
      pantalla.style.setProperty('--rx', (38 * (1 - e)).toFixed(2) + 'deg');
      pantalla.style.setProperty('--esc', (0.82 + 0.18 * e).toFixed(3));
      pantalla.style.setProperty('--ty', (60 * (1 - e)).toFixed(1) + 'px');
    }
    window.addEventListener('scroll', function () { if (!pendiente) { pendiente = true; requestAnimationFrame(inclina); } }, { passive: true });
    window.addEventListener('resize', inclina); inclina();
  }
})();
