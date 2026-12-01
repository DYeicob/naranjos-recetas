// NaranjOS · idioma (ES/EN) y tema cítrico guardados en este navegador
(function () {
  var COLORES = { naranja: '#c9420c,#ff8700,#ffb02e', sanguina: '#7a1020,#e0393e,#ff8a6a', lima: '#3f7a12,#9ccc2c,#d9f27a',
                  pomelo: '#b3325a,#ff6f91,#ffc0cc', limon: '#b08a00,#f2d200,#fff27a', brisa: '#1d4f9e,#3d9bff,#a8d4ff' };
  var l = null, t = null;
  try { l = localStorage.getItem('naranjos-idioma'); t = localStorage.getItem('naranjos-tema'); } catch (e) {}
  if (!l) l = ((navigator.language || 'es').slice(0, 2) === 'en') ? 'en' : 'es';
  if (t && COLORES[t]) {
    var c = COLORES[t].split(','), r = document.documentElement.style;
    r.setProperty('--acento-osc', c[0]); r.setProperty('--acento', c[1]); r.setProperty('--acento-cla', c[2]);
  }
  function pon(x) { document.body.classList.toggle('en', x === 'en'); document.documentElement.lang = x; }
  window.cambiaIdioma = function () {
    var x = document.body.classList.contains('en') ? 'es' : 'en';
    pon(x); try { localStorage.setItem('naranjos-idioma', x); } catch (e) {}
  };
  document.addEventListener('DOMContentLoaded', function () { if (!document.body.hasAttribute('data-idioma-fijo')) pon(l); });
})();
