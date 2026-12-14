// NaranjOS · portada: pinceladas de partículas girando alrededor del logo (WebGL, sin librerías)
// El logo va en medio: primero se pintan las partículas de detrás, luego el logo y luego las de delante.
(function () {
  'use strict';
  var lienzo = document.getElementById('zumo');
  if (!lienzo) return;
  var quieto = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var gl = lienzo.getContext('webgl', { antialias: true, premultipliedAlpha: false, alpha: true });
  if (!gl) { document.documentElement.classList.add('sin-webgl'); return; }

  var BANDAS = 7, N = window.innerWidth < 700 ? 7000 : 14000;

  var VS = [
    'attribute float a_banda; attribute float a_t; attribute vec2 a_off; attribute float a_mezcla; attribute float a_alfa;',
    'uniform float u_tiempo; uniform mat3 u_rot; uniform mat3 u_bm[7]; uniform float u_vel[7];',
    'uniform float u_lado; uniform float u_esc; uniform float u_aspecto; uniform float u_px;',
    'uniform vec3 u_pal0; uniform vec3 u_pal1; uniform vec3 u_pal2;',
    'varying vec3 v_color; varying float v_alfa;',
    'void main(){',
    '  int b = int(a_banda + 0.5);',
    '  mat3 m = u_bm[0]; float v = u_vel[0];',
    '  for (int i = 1; i < 7; i++) { if (i == b) { m = u_bm[i]; v = u_vel[i]; } }',
    '  float ang = a_t + u_tiempo * v;',
    '  float r = 1.0 + a_off.x;',
    '  vec3 p = m * vec3(cos(ang) * r, sin(ang) * r, a_off.y);',
    '  p = u_rot * p;',
    '  float z = 3.4 - p.z;',
    '  vec2 q = p.xy / z * 2.6 * u_esc;',
    '  gl_Position = vec4(q.x / u_aspecto, q.y, 0.0, 1.0);',
    '  float delante = step(0.0, p.z);',
    '  v_alfa = a_alfa * mix(1.0 - delante, delante, u_lado) * (0.55 + 0.45 * clamp(p.z + 1.0, 0.0, 2.0) / 2.0);',
    '  gl_PointSize = u_px * (1.8 + 2.2 * a_alfa) * 3.4 / z;',
    '  vec3 c = a_mezcla < 0.5 ? mix(u_pal0, u_pal1, a_mezcla * 2.0) : mix(u_pal1, u_pal2, (a_mezcla - 0.5) * 2.0);',
    '  v_color = c * (0.75 + 0.35 * clamp(p.z + 0.6, 0.0, 1.0));',
    '}'
  ].join('\n');
  var FS = [
    'precision mediump float; varying vec3 v_color; varying float v_alfa;',
    'void main(){ vec2 d = gl_PointCoord - 0.5; float r = dot(d, d); if (r > 0.25 || v_alfa < 0.01) discard;',
    '  gl_FragColor = vec4(v_color, v_alfa * smoothstep(0.25, 0.05, r)); }'
  ].join('\n');
  var VS_LOGO = [
    'attribute vec2 a_p; uniform mat3 u_rot; uniform float u_esc; uniform float u_aspecto; uniform float u_flota; varying vec2 v_uv;',
    'void main(){ v_uv = vec2(a_p.x * 0.5 + 0.5, 0.5 - a_p.y * 0.5);',
    '  vec3 p = u_rot * vec3(a_p * 0.92, 0.0); p.y += u_flota; float z = 3.4 - p.z;',
    '  vec2 q = p.xy / z * 2.6 * u_esc; gl_Position = vec4(q.x / u_aspecto, q.y, 0.0, 1.0); }'
  ].join('\n');
  var FS_LOGO = 'precision mediump float; uniform sampler2D u_tex; varying vec2 v_uv; void main(){ gl_FragColor = texture2D(u_tex, v_uv); }';

  function prog(vs, fs) {
    function sh(t, s) { var x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x);
      if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(x)); return x; }
    var p = gl.createProgram(); gl.attachShader(p, sh(gl.VERTEX_SHADER, vs)); gl.attachShader(p, sh(gl.FRAGMENT_SHADER, fs));
    gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p)); return p;
  }
  var P, PL;
  try { P = prog(VS, FS); PL = prog(VS_LOGO, FS_LOGO); }
  catch (e) { document.documentElement.classList.add('sin-webgl'); return; }

  // ---- pinceladas: cada banda es un arco inclinado, más grueso en medio y afilado en las puntas
  function azar(s) { var x = Math.sin(s) * 43758.5453; return x - Math.floor(x); }
  function gauss(s) { return (azar(s) + azar(s + 1.7) + azar(s + 3.1) - 1.5) / 1.5; }
  var bandas = [];
  for (var b = 0; b < BANDAS; b++) {
    bandas.push({
      inc: 0.35 + b * 0.37 + azar(b * 9.1) * 0.25,   // inclinación
      giro: b * 0.9 + azar(b * 3.3) * 1.2,           // orientación
      tramo: 3.4 + azar(b * 5.5) * 2.0,              // largo del arco (radianes)
      vel: (0.10 + azar(b * 7.7) * 0.14) * (b % 2 ? 1 : 1.25),
      ancho: 0.05 + azar(b * 2.2) * 0.05,
      tono: b / (BANDAS - 1)
    });
  }
  var datos = new Float32Array(N * 6);
  for (var i = 0; i < N; i++) {
    var bi = i % BANDAS, B = bandas[bi], s = i * 1.618 + 0.5;
    var u = azar(s);                                   // posición a lo largo del arco
    var fin = Math.min(u / 0.18, (1 - u) / 0.35, 1);    // afilado de la pincelada
    var cerdas = Math.floor(azar(s + 9) * 7) / 6 - 0.5; // «cerdas»: hilos paralelos
    datos[i * 6] = bi;
    datos[i * 6 + 1] = u * B.tramo + B.giro;
    datos[i * 6 + 2] = (cerdas * B.ancho * 1.6 + gauss(s + 2) * B.ancho * 0.35) * fin;
    datos[i * 6 + 3] = gauss(s + 4) * B.ancho * 0.8 * fin;
    datos[i * 6 + 4] = Math.min(1, Math.max(0, B.tono * 0.75 + azar(s + 6) * 0.35 - 0.05));
    datos[i * 6 + 5] = Math.max(0, fin) * (0.35 + azar(s + 8) * 0.65);
  }
  var buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf); gl.bufferData(gl.ARRAY_BUFFER, datos, gl.STATIC_DRAW);
  var quad = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, quad);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);

  function rotX(a) { var c = Math.cos(a), s = Math.sin(a); return [1, 0, 0, 0, c, s, 0, -s, c]; }
  function rotY(a) { var c = Math.cos(a), s = Math.sin(a); return [c, 0, -s, 0, 1, 0, s, 0, c]; }
  function rotZ(a) { var c = Math.cos(a), s = Math.sin(a); return [c, s, 0, -s, c, 0, 0, 0, 1]; }
  function mul(a, b) { var r = []; for (var c = 0; c < 3; c++) for (var f = 0; f < 3; f++) {
    r[c * 3 + f] = a[f] * b[c * 3] + a[3 + f] * b[c * 3 + 1] + a[6 + f] * b[c * 3 + 2]; } return r; }
  var bm = [], vel = [];
  bandas.forEach(function (B) { bm = bm.concat(mul(rotZ(B.giro * 0.7), mul(rotX(B.inc), rotY(B.giro * 0.4)))); vel.push(B.vel); });

  // ---- logo como textura
  var tex = gl.createTexture(), hayLogo = false, img = new Image();
  img.onload = function () {
    gl.bindTexture(gl.TEXTURE_2D, tex);
    gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, img);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    hayLogo = true; if (quieto) pinta(0);
  };
  img.src = lienzo.getAttribute('data-logo') || 'img/logo-512.webp';

  // ---- colores: los del logo, o los del tema cítrico elegido
  function hex(h) { h = h.replace('#', ''); return [0, 2, 4].map(function (k) { return parseInt(h.substr(k, 2), 16) / 255; }); }
  var pal = [hex('#c9420c'), hex('#ff8700'), hex('#ffb02e')], meta = pal.map(function (c) { return c.slice(); });
  window.naranjosZumo = {
    colores: function (a, b, c) { meta = [hex(a), hex(b), hex(c)]; if (quieto) { pal = meta; pinta(0); } },
    logo: function (u) { if (img.src.slice(-u.length) !== u) img.src = u; }   // (7z30) el logo del tema cítrico
  };

  var aspecto = 1, px = 1;
  function medida() {
    var dpr = Math.min(window.devicePixelRatio || 1, 2), r = lienzo.getBoundingClientRect();
    lienzo.width = Math.max(1, Math.round(r.width * dpr)); lienzo.height = Math.max(1, Math.round(r.height * dpr));
    gl.viewport(0, 0, lienzo.width, lienzo.height); aspecto = r.width / Math.max(1, r.height); px = dpr * Math.min(1.6, r.height / 420);
  }
  window.addEventListener('resize', function () { medida(); if (quieto) pinta(0); }); medida();

  var raton = [0, 0], suave = [0, 0];
  window.addEventListener('pointermove', function (e) {
    raton[0] = e.clientX / window.innerWidth - 0.5; raton[1] = e.clientY / window.innerHeight - 0.5;
  }, { passive: true });

  function U(p, n) { return gl.getUniformLocation(p, n); }
  var A = ['a_banda', 'a_t', 'a_off', 'a_mezcla', 'a_alfa'].map(function (n) { return gl.getAttribLocation(P, n); });
  var AL = gl.getAttribLocation(PL, 'a_p');

  function particulas(t, rot, lado) {
    gl.useProgram(P); gl.bindBuffer(gl.ARRAY_BUFFER, buf);
    var tamanos = [1, 1, 2, 1, 1], des = [0, 1, 2, 4, 5];
    for (var k = 0; k < 5; k++) { gl.enableVertexAttribArray(A[k]); gl.vertexAttribPointer(A[k], tamanos[k], gl.FLOAT, false, 24, des[k] * 4); }
    gl.uniform1f(U(P, 'u_tiempo'), t); gl.uniformMatrix3fv(U(P, 'u_rot'), false, rot);
    gl.uniformMatrix3fv(U(P, 'u_bm'), false, bm); gl.uniform1fv(U(P, 'u_vel'), vel);
    gl.uniform1f(U(P, 'u_lado'), lado); gl.uniform1f(U(P, 'u_esc'), Math.min(1, aspecto) * 0.95);
    gl.uniform1f(U(P, 'u_aspecto'), aspecto); gl.uniform1f(U(P, 'u_px'), px);
    gl.uniform3fv(U(P, 'u_pal0'), pal[0]); gl.uniform3fv(U(P, 'u_pal1'), pal[1]); gl.uniform3fv(U(P, 'u_pal2'), pal[2]);
    gl.drawArrays(gl.POINTS, 0, N);
    for (k = 0; k < 5; k++) gl.disableVertexAttribArray(A[k]);
  }
  function logo(t, rot) {
    if (!hayLogo) return;
    gl.useProgram(PL); gl.bindBuffer(gl.ARRAY_BUFFER, quad);
    gl.enableVertexAttribArray(AL); gl.vertexAttribPointer(AL, 2, gl.FLOAT, false, 0, 0);
    gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, tex); gl.uniform1i(U(PL, 'u_tex'), 0);
    gl.uniformMatrix3fv(U(PL, 'u_rot'), false, rot); gl.uniform1f(U(PL, 'u_esc'), Math.min(1, aspecto) * 0.95);
    gl.uniform1f(U(PL, 'u_aspecto'), aspecto); gl.uniform1f(U(PL, 'u_flota'), quieto ? 0 : Math.sin(t * 0.9) * 0.04);
    gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    gl.disableVertexAttribArray(AL);
  }

  function pinta(ms) {
    var t = ms / 1000;
    for (var c = 0; c < 3; c++) for (var k = 0; k < 3; k++) pal[c][k] += (meta[c][k] - pal[c][k]) * 0.06;
    suave[0] += (raton[0] - suave[0]) * 0.05; suave[1] += (raton[1] - suave[1]) * 0.05;
    var rot = mul(rotX(0.28 + suave[1] * 0.5), rotY(suave[0] * 0.7 + (quieto ? 0.3 : t * 0.07)));
    var rotLogo = mul(rotX(suave[1] * 0.35), rotY(suave[0] * 0.5));
    gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); gl.enable(gl.BLEND);
    gl.blendFunc(gl.SRC_ALPHA, gl.ONE); particulas(t, rot, 0);
    logo(t, rotLogo);
    gl.blendFunc(gl.SRC_ALPHA, gl.ONE); particulas(t, rot, 1);
  }

  var visible = true;
  if ('IntersectionObserver' in window) new IntersectionObserver(function (e) { visible = e[0].isIntersecting; }).observe(lienzo);
  if (quieto) { pinta(0); return; }
  function bucle(ms) { if (visible && !document.hidden) pinta(ms); requestAnimationFrame(bucle); }
  requestAnimationFrame(bucle);
})();
