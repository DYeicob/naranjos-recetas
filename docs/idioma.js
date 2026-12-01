(function () {
  var l = null;
  try { l = localStorage.getItem('naranjos-idioma'); } catch (e) {}
  if (!l) l = ((navigator.language || 'es').slice(0, 2) === 'en') ? 'en' : 'es';
  function pon(x) { document.body.classList.toggle('en', x === 'en'); document.documentElement.lang = x; }
  window.cambiaIdioma = function () {
    var x = document.body.classList.contains('en') ? 'es' : 'en';
    pon(x); try { localStorage.setItem('naranjos-idioma', x); } catch (e) {}
  };
  document.addEventListener('DOMContentLoaded', function () { pon(l); });
})();
