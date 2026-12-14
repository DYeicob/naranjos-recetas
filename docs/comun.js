// NaranjOS · lo común de todas las páginas de la web (7z28): fondo de pulpa que se aparta del cursor, barra de lectura,
// botones imán y botón de copiar en los bloques de código. Se para si no se ve o si pides menos movimiento.
(function () {
  'use strict';
  var raiz = document.documentElement;
  raiz.classList.add('js');
  var quieto = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fino = window.matchMedia && window.matchMedia('(pointer: fine)').matches;
  function acento() { return getComputedStyle(raiz).getPropertyValue('--acento').trim() || '#ff8700'; }

  function arranca() {
    // ---- fondo: puntos de pulpa
    var c = document.getElementById('pulpa');
    if (!c) { c = document.createElement('canvas'); c.id = 'pulpa'; c.setAttribute('aria-hidden', 'true'); document.body.prepend(c); }
    var g = c.getContext('2d'), dpr = Math.min(window.devicePixelRatio || 1, 1.5), w = 0, h = 0, pts = [], PASO = 38;
    var rx = -9999, ry = -9999, sx = -9999, sy = -9999, vivo = false, col = acento();
    function medida() {
      w = window.innerWidth; h = window.innerHeight; c.width = Math.round(w * dpr); c.height = Math.round(h * dpr);
      g.setTransform(dpr, 0, 0, dpr, 0, 0); pts = [];
      for (var y = PASO / 2; y < h + PASO; y += PASO) for (var x = (Math.round(y / PASO) % 2 ? PASO / 2 : 0); x < w + PASO; x += PASO) pts.push([x, y]);
      pinta();
    }
    function pinta() {
      g.clearRect(0, 0, w, h);
      var R = 150, R2 = R * R, cerca = [];
      g.fillStyle = 'rgba(255,240,225,0.075)'; g.beginPath();
      for (var i = 0; i < pts.length; i++) {
        var p = pts[i], dx = p[0] - sx, dy = p[1] - sy, d2 = dx * dx + dy * dy;
        if (d2 < R2) { var d = Math.sqrt(d2) || 1, f = 1 - d / R, e = f * f * 16; cerca.push([p[0] + dx / d * e, p[1] + dy / d * e, f]); continue; }
        g.rect(p[0] - 1, p[1] - 1, 2, 2);
      }
      g.fill(); g.fillStyle = col;
      for (var k = 0; k < cerca.length; k++) { var q = cerca[k], r = 1 + q[2] * 1.6; g.globalAlpha = .15 + q[2] * .6; g.fillRect(q[0] - r, q[1] - r, r * 2, r * 2); }
      g.globalAlpha = 1;
    }
    function bucle() {
      sx += (rx - sx) * .16; sy += (ry - sy) * .16; pinta();
      if (Math.abs(rx - sx) + Math.abs(ry - sy) > .4 && !document.hidden) requestAnimationFrame(bucle); else vivo = false;
    }
    window.addEventListener('resize', medida); medida();
    window.naranjosPulpa = function () { col = acento(); pinta(); };
    if (!quieto && fino) {
      window.addEventListener('pointermove', function (e) {
        rx = e.clientX; ry = e.clientY; if (sx < -999) { sx = rx; sy = ry; }
        if (!vivo) { vivo = true; requestAnimationFrame(bucle); }
      }, { passive: true });
      document.addEventListener('pointerleave', function () { rx = ry = sx = sy = -9999; pinta(); });
    }

    // ---- barra de lectura
    var barra = document.querySelector('.progreso');
    if (!barra) { barra = document.createElement('div'); barra.className = 'progreso'; barra.setAttribute('aria-hidden', 'true'); barra.innerHTML = '<i></i>'; document.body.prepend(barra); }
    var pend = false;
    function lee() {
      pend = false; var alto = document.documentElement.scrollHeight - window.innerHeight;
      barra.style.setProperty('--leido', alto > 0 ? (window.scrollY / alto).toFixed(4) : 0);
      document.dispatchEvent(new CustomEvent('naranjos:scroll'));
    }
    window.addEventListener('scroll', function () { if (!pend) { pend = true; requestAnimationFrame(lee); } }, { passive: true });
    window.addEventListener('resize', lee); lee();

    // ---- botones imán
    if (fino && !quieto) [].forEach.call(document.querySelectorAll('.iman'), function (b) {
      b.addEventListener('pointermove', function (e) {
        var r = b.getBoundingClientRect();
        b.style.setProperty('--mx', ((e.clientX - r.left - r.width / 2) * .22).toFixed(1) + 'px');
        b.style.setProperty('--my', ((e.clientY - r.top - r.height / 2) * .32).toFixed(1) + 'px');
      });
      b.addEventListener('pointerleave', function () { b.style.setProperty('--mx', '0px'); b.style.setProperty('--my', '0px'); });
    });

    // ---- copiar los bloques de código
    [].forEach.call(document.querySelectorAll('main pre'), function (pre) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'copia-pre';
      b.innerHTML = '<span data-es>Copiar</span><span data-en>Copy</span>';
      b.addEventListener('click', function () {
        var texto = (pre.querySelector('code') || pre).textContent.replace(/\n$/, '');
        function hecho() { b.classList.add('hecho'); setTimeout(function () { b.classList.remove('hecho'); }, 1500); }
        if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(texto).then(hecho, viejo); else viejo();
        function viejo() { var a = document.createElement('textarea'); a.value = texto; a.style.position = 'fixed'; a.style.opacity = 0; document.body.appendChild(a); a.select();
          try { document.execCommand('copy'); hecho(); } catch (e) {} a.remove(); }
      });
      pre.appendChild(b);
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', arranca); else arranca();
})();
