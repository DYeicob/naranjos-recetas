#!/usr/bin/env python3
# NaranjOS · construye la web de documentación en docs/ (GitHub Pages: rama main, carpeta /docs)
#   python3 herramientas/construye-web.py        (desde la raíz del repositorio)
# Páginas: instalar, estado, manual (es/en), licencias. La portada (docs/index.html) se retoca, no se rehace.
# Se puede repetir: da siempre el mismo resultado.
import pathlib, re, sys
import markdown

R = pathlib.Path(".")
D = R / "docs"
D.mkdir(exist_ok=True)
GH = "https://github.com/DYeicob/naranjos-recetas"
FPR = "24D2 0F18 D4A5 1E6B 5222 A5A2 FCCC 1B88 ED99 63AD"
VER = "0.1"
ISO = "naranjos-%s-x86_64.iso" % VER

CSS = """
:root { --fondo:#121212; --sup:#1c1c1c; --texto:#e6e6e6; --apagado:#8a8a8a; --acento:#ff8700; --acento2:#ffaf5f; }
* { box-sizing: border-box; margin: 0; }
body { background: var(--fondo); color: var(--texto); font: 17px/1.65 system-ui, -apple-system, "Segoe UI", sans-serif; }
a { color: var(--acento); }
nav { position: sticky; top: 0; z-index: 5; background: #121212ee; backdrop-filter: blur(6px); border-bottom: 1px solid #222;
      display: flex; gap: 1.1rem; align-items: center; padding: .7rem 1.2rem; flex-wrap: wrap; }
nav a { text-decoration: none; color: var(--texto); }
nav a.activa { color: var(--acento); font-weight: 600; }
nav .marca { font-weight: 700; margin-right: auto; }
nav .marca span { color: var(--acento); }
nav button { background: var(--sup); border: 1px solid #333; color: var(--texto); border-radius: 10px; padding: .25rem .7rem; cursor: pointer; }
main { max-width: 52rem; margin: 0 auto; padding: 2rem 1.3rem 5rem; }
h1 { font-size: 2.2rem; letter-spacing: -.02em; margin: 1rem 0 .6rem; }
h1 span { color: var(--acento); }
h2 { font-size: 1.5rem; margin: 2.4rem 0 .8rem; color: var(--acento2); }
h3 { font-size: 1.15rem; margin: 1.6rem 0 .5rem; }
p, ul, ol, pre, table, .aviso { margin: .8rem 0; }
ul, ol { padding-left: 1.4rem; }
li { margin: .25rem 0; }
code { background: #1e1e1e; color: var(--acento2); padding: .1rem .4rem; border-radius: 6px; font-size: .93em; }
pre { background: #181818; border: 1px solid #2a2a2a; border-radius: 12px; padding: .9rem 1.1rem; overflow-x: auto; }
pre code { background: none; padding: 0; color: var(--texto); }
table { border-collapse: collapse; width: 100%; display: block; overflow-x: auto; }
th, td { border: 1px solid #2a2a2a; padding: .45rem .7rem; text-align: left; vertical-align: top; }
th { background: var(--sup); }
.aviso { background: #2a1600; border: 1px solid #ff870066; border-radius: 12px; padding: .8rem 1.1rem; }
.aviso.ok { background: #0f2214; border-color: #3fae5a88; }
.paso { counter-increment: paso; }
.paso h2::before { content: counter(paso) ". "; color: var(--acento); }
main.pasos { counter-reset: paso; }
footer { color: var(--apagado); text-align: center; padding: 2rem; border-top: 1px solid #222; font-size: .9rem; }
[data-en] { display: none; } body.en [data-es] { display: none; } body.en [data-en] { display: revert; }
body.en span[data-en], body.en a[data-en], body.en b[data-en] { display: inline; }
"""

JS = """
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
"""

PAGINAS = [("index.html", "Inicio", "Home"), ("instalar.html", "Instalar", "Install"), ("manual.html", "Manual", "Manual"),
           ("estado.html", "Estado", "Status"), ("licencias.html", "Licencias", "Licences")]


def nav(activa):
    h = '<nav><a class="marca" href="index.html">Naranj<span>OS</span></a>'
    for f, es, en in PAGINAS:
        c = ' class="activa"' if f == activa else ""
        h += '<a%s href="%s"><span data-es>%s</span><span data-en>%s</span></a>' % (c, f, es, en)
    h += '<a href="%s" target="_blank" rel="noopener">GitHub</a>' % GH
    h += '<button onclick="cambiaIdioma()" aria-label="Idioma / Language">ES / EN</button></nav>'
    return h


def pagina(nombre, titulo_es, titulo_en, cuerpo, activa=None, clase="", lang="es"):
    html = """<!DOCTYPE html>
<html lang="%s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s — NaranjOS</title>
<link rel="icon" href="logo.svg" type="image/svg+xml">
<link rel="stylesheet" href="estilo.css">
<script src="idioma.js"></script>
</head>
<body>
%s
<main%s>
%s
</main>
<footer>NaranjOS · <span data-es>software libre; arte CC BY-SA 4.0</span><span data-en>free software; artwork CC BY-SA 4.0</span> · <a href="licencias.html"><span data-es>Licencias y aviso legal</span><span data-en>Licences and legal notice</span></a></footer>
</body>
</html>
""" % (lang, titulo_es, nav(activa or nombre), (' class="%s"' % clase) if clase else "", cuerpo)
    (D / nombre).write_text(html)


def md(texto):
    return markdown.markdown(texto, extensions=["tables", "fenced_code", "toc", "sane_lists"])


# ---------------------------------------------------------------- instalar
def es_en(es, en):
    return '<div data-es>\n%s\n</div>\n<div data-en>\n%s\n</div>' % (md(es), md(en))


def pagina_instalar():
    partes = []
    partes.append("""<h1><span data-es>Instalar</span><span data-en>Install</span> Naranj<span>OS</span></h1>""")
    partes.append(es_en("""Esta guía va de la descarga al primer arranque. NaranjOS %s «Semilla» es una **versión de prueba**: léela entera antes de tocar tu disco.

<div class="aviso">Instalar NaranjOS puede <b>borrar datos</b>. El instalador te lo avisa antes y te pide escribir <code>SI</code>, pero haz una copia de lo importante antes de empezar.</div>""" % VER,
                        """This guide goes from the download to the first boot. NaranjOS %s "Semilla" is a **test release**: read it all before touching your disk.

<div class="aviso">Installing NaranjOS can <b>erase data</b>. The installer warns you first and asks you to type <code>SI</code> (yes), but back up anything important before you start.</div>""" % VER))
    partes.append('<div class="paso">' + es_en("""## Lo que necesitas

- Un PC **x86_64 con UEFI** (los equipos con BIOS antigua no valen).
- Un **USB de 4 GB o más**. Se borra entero.
- **25 GB libres como mínimo** en el disco donde vayas a instalar.
- Internet, para actualizar y para instalar aplicaciones desde Flathub.
- Secure Boot puede estar activado: NaranjOS arranca con él.""",
                                      """## What you need

- An **x86_64 PC with UEFI** (old BIOS-only machines will not work).
- A **USB stick of 4 GB or more**. It is erased completely.
- **At least 25 GB free** on the disk where you will install.
- Internet, to update and to install apps from Flathub.
- Secure Boot can stay on: NaranjOS boots with it.""") + "</div>")
    partes.append('<div class="paso">' + es_en("""## Descargar

Ve a la página de [versiones (Releases)](%s/releases) y baja de la versión de NaranjOS estos ficheros:

- `%s` — la imagen del sistema (unos 1,8 GB).
- `%s.sha256` — su suma de comprobación.
- `%s.sha256.asc` — la firma de esa suma.
- `%s.paquetes.tsv` — lista de paquetes con su licencia (opcional).

Mientras no haya versión oficial, la página marca la descarga como **prueba (pre-release)**.""" % (GH, ISO, ISO, ISO, ISO[:-4]),
                                      """## Download

Go to the [Releases](%s/releases) page and download these files from the NaranjOS release:

- `%s` — the system image (about 1.8 GB).
- `%s.sha256` — its checksum.
- `%s.sha256.asc` — the signature of that checksum.
- `%s.paquetes.tsv` — list of packages with their licences (optional).

Until there is an official release, the page marks the download as a **pre-release**.""" % (GH, ISO, ISO, ISO, ISO[:-4])) + "</div>")
    partes.append('<div class="paso">' + es_en("""## Comprobar que la descarga es buena

En la carpeta donde guardaste los ficheros:

```
sha256sum -c %s.sha256
```

Debe decir `OK`. Después, comprueba que la suma está firmada por NaranjOS:

```
curl -fsSLO https://raw.githubusercontent.com/DYeicob/naranjos-recetas/main/claves/naranjos-packager.asc
gpg --import naranjos-packager.asc
gpg --verify %s.sha256.asc
```

La huella de la clave de NaranjOS es:

```
%s
```

Si la huella es otra o la comprobación falla, **no uses esa imagen**.""" % (ISO, ISO, FPR),
                                      """## Check that the download is good

In the folder where you saved the files:

```
sha256sum -c %s.sha256
```

It must say `OK`. Then check that the checksum is signed by NaranjOS:

```
curl -fsSLO https://raw.githubusercontent.com/DYeicob/naranjos-recetas/main/claves/naranjos-packager.asc
gpg --import naranjos-packager.asc
gpg --verify %s.sha256.asc
```

The NaranjOS key fingerprint is:

```
%s
```

If the fingerprint differs or the check fails, **do not use that image**.""" % (ISO, ISO, FPR)) + "</div>")
    partes.append('<div class="paso">' + es_en("""## Grabar el USB

**Cuidado:** elige bien el dispositivo, porque se borra por completo.

- **Linux:** identifica el USB con `lsblk` y graba la imagen (cambia `sdX` por tu USB, sin número):

  ```
  sudo dd if=%s of=/dev/sdX bs=4M status=progress conv=fsync
  ```

- **Windows:** [Rufus](https://rufus.ie) en **modo DD**.""" % ISO,
                                      """## Write the USB stick

**Careful:** pick the right device, because it is erased completely.

- **Linux:** find the stick with `lsblk` and write the image (replace `sdX` with your stick, no number):

  ```
  sudo dd if=%s of=/dev/sdX bs=4M status=progress conv=fsync
  ```

- **Windows:** [Rufus](https://rufus.ie) in **DD mode**.""" % ISO) + "</div>")
    partes.append('<div class="paso">' + es_en("""## Arrancar y probar

Arranca el PC desde el USB (suele ser una tecla como F12, F9 o Esc al encender) y elige **«Probar NaranjOS»**.

Es una sesión en vivo: funciona en la memoria y **no se guarda nada**. Sirve para ver si tu teclado, tu WiFi y tu pantalla van bien antes de instalar.""",
                                      """## Boot and try it

Boot the PC from the USB stick (usually a key such as F12, F9 or Esc at power-on) and choose **"Probar NaranjOS"** (Try NaranjOS).

It is a live session: it runs from memory and **nothing is saved**. Use it to check that your keyboard, WiFi and screen work before installing.""") + "</div>")
    partes.append('<div class="paso">' + es_en("""## Instalar

En la sesión en vivo pulsa **Super + Espacio** (Super es la tecla de Windows) y elige **«Instalar NaranjOS»**.

- Puedes instalar en **el disco entero** o en **el espacio libre** de un disco, junto a Windows u otro Linux.
- El sistema queda **cifrado** (LUKS2) y en Btrfs, con «fotos» del sistema para volver atrás.
- El instalador está en **español e inglés**.
- Antes de borrar nada te lo dice y tienes que escribir `SI`.
- Con Secure Boot, el instalador crea una **clave propia de tu equipo** (MOK). Puede que, al arrancar por primera vez, el equipo te pida confirmarla: sigue las indicaciones de la pantalla.""",
                                      """## Install

In the live session press **Super + Space** (Super is the Windows key) and choose **"Instalar NaranjOS"** (Install NaranjOS).

- You can install on **the whole disk** or in **the free space** of a disk, next to Windows or another Linux.
- The system is **encrypted** (LUKS2) and uses Btrfs, with system "snapshots" to go back.
- The installer is in **Spanish and English**.
- It tells you before erasing anything and you must type `SI` (yes).
- With Secure Boot, the installer creates a **key of your own** for your computer (MOK). On the first boot the computer may ask you to confirm it: follow the on-screen instructions.""") + "</div>")
    partes.append('<div class="paso">' + es_en("""## Primer arranque

1. Entra con tu usuario y tu contraseña.
2. **Super + Enter** abre una terminal; **Super + H** abre el [manual](manual.html).
3. Actualiza el sistema con `zumo actualiza`. Antes de cada actualización se hace una foto del sistema.
4. Para aplicaciones como Firefox, usa Flathub: `flatpak install flathub org.mozilla.firefox` (más en el manual, apartado 9).""",
                                      """## First boot

1. Sign in with your user name and password.
2. **Super + Enter** opens a terminal; **Super + H** opens the [manual](manual.html).
3. Update the system with `zumo actualiza`. A system snapshot is taken before every update.
4. For apps such as Firefox, use Flathub: `flatpak install flathub org.mozilla.firefox` (more in the manual, section 9).""") + "</div>")
    partes.append(es_en("""## Si algo no va

Mira el apartado 10, «Problemas frecuentes», del [manual](manual.html) y cuéntanos qué te ha pasado en [GitHub](%s/issues), con el modelo de tu equipo. Mira también la página de [estado](estado.html): ahí está lo que todavía no funciona o no se ha probado.""" % GH,
                        """## If something goes wrong

See "Common problems" (section 10) in the [manual](manual.html) and tell us what happened on [GitHub](%s/issues), with your computer's model. Also check the [status](estado.html) page: it lists what does not work yet or has not been tested.""" % GH))
    pagina("instalar.html", "Instalar", "Install", "\n".join(partes), clase="pasos")


# ---------------------------------------------------------------- estado
def pagina_estado():
    es = """# Estado de NaranjOS %s «Semilla»

Lo que ya funciona, lo que no se ha probado y lo que falta, sin adornos.

## Lo que funciona

- El sistema instalado se usa a diario en el portátil del autor: escritorio Hyprland, temas, fotos del sistema, `zumo`, seguridad (`peel`), hibernación, escritura en chino, japonés y coreano, y el tiempo y el mar en la barra.
- La imagen ISO (sesión en vivo, instalador en español e inglés, instalación en el espacio libre, Flathub, consola de IA) está probada en **QEMU**.
- El repositorio de paquetes está publicado y firmado; el código fuente de todo, también.

## Lo que aún no se ha probado

- **La ISO desde un USB en un PC real.** Es lo principal que falta. Por eso la primera publicación es una **prueba (pre-release)**.
- **Dos monitores** con los escritorios separados por monitor.
- Hibernar con mucha memoria en uso: hace falta un archivo de hibernación tan grande como la memoria.

## Lo que falta

- **Idiomas:** solo español e inglés. Los demás llegarán con revisión de hablantes nativos.
- **Zhuyin** (chino fonético): hay Pinyin y Cangjie, además de japonés y coreano.
- **Instalación rápida:** copiar el sistema al disco tarda unos minutos.
- **Solo x86_64 con UEFI:** no hay versión para ARM ni para Apple Silicon, ni para BIOS antigua.

## Importante

- NaranjOS está hecho **con ayuda de inteligencia artificial** y se ofrece **sin garantía de ningún tipo**.
- Los datos del tiempo y del mar vienen de [Open-Meteo](https://open-meteo.com) (CC BY 4.0) y son **orientativos**: las mareas y las corrientes tienen una resolución de unos 8 km y no sustituyen al parte oficial ni al almanaque náutico.
- Cualquier cosa que pida una cuenta o dinero queda fuera, por decisión del proyecto.""" % VER
    en = """# NaranjOS %s "Semilla" status

What works, what has not been tested and what is missing, plainly.

## What works

- The installed system is used daily on the author's laptop: Hyprland desktop, themes, system snapshots, `zumo`, security (`peel`), hibernation, typing in Chinese, Japanese and Korean, and weather and sea conditions in the bar.
- The ISO image (live session, installer in Spanish and English, install into free space, Flathub, AI console) has been tested in **QEMU**.
- The package repository is published and signed; so is the source code of everything.

## What has not been tested yet

- **The ISO from a USB stick on a real PC.** This is the main gap. That is why the first release is a **test (pre-release)**.
- **Two monitors** with per-monitor workspaces.
- Hibernating with a lot of memory in use: the hibernation file needs to be as big as the memory.

## What is missing

- **Languages:** only Spanish and English. More will come with review by native speakers.
- **Zhuyin** (phonetic Chinese): there are Pinyin and Cangjie, plus Japanese and Korean.
- **Fast install:** copying the system to disk takes a few minutes.
- **x86_64 with UEFI only:** no ARM or Apple Silicon version, and no old-BIOS support.

## Important

- NaranjOS is built **with the help of artificial intelligence** and is offered **without warranty of any kind**.
- Weather and sea data come from [Open-Meteo](https://open-meteo.com) (CC BY 4.0) and are **indicative only**: tides and currents have a resolution of about 8 km and do not replace the official forecast or the nautical almanac.
- Anything that needs an account or money is out, by project decision.""" % VER
    pagina("estado.html", "Estado", "Status", es_en(es, en))


# ---------------------------------------------------------------- manual
def pagina_manual():
    for fich, salida, lang, titulo in (("naranjos-escritorio/manual.md", "manual.html", "es", "Manual"),
                                       ("naranjos-escritorio/manual-en.md", "manual-en.html", "en", "Manual")):
        p = R / fich
        if not p.exists():
            sys.exit("Falta " + fich)
        cuerpo = md(p.read_text())
        otra = ("manual-en.html", "English version") if lang == "es" else ("manual.html", "Versión en español")
        cuerpo = '<p><a href="%s">%s</a></p>\n' % otra + cuerpo
        html = cuerpo
        # el manual tiene su idioma: la página fija el idioma de la interfaz de ese manual
        pagina(salida, titulo, titulo, html, activa="manual.html", lang=lang)
    # la versión inglesa muestra la interfaz en inglés
    f = D / "manual-en.html"
    k = f.read_text().replace("<body>", '<body class="en">', 1)
    f.write_text(k)


# ---------------------------------------------------------------- licencias
def pagina_licencias():
    aviso = (R / "AVISO-LEGAL.md").read_text()
    lic = (R / "LICENCIAS.md").read_text()
    nota = """> *English:* NaranjOS is free software made of other projects' free software, each under its own licence. The recipes and NaranjOS tools are GPL-3.0-or-later; the artwork is CC BY-SA 4.0. Source code of every package is in the [`naranjos-fuentes` release](%s/releases/tag/naranjos-fuentes). NaranjOS is built with the help of AI and comes with no warranty of any kind. The legal text below is in Spanish.

""" % GH
    cuerpo = md(nota + aviso) + "<hr>\n" + md(lic)
    cuerpo = cuerpo.replace("(LICENCIAS.md)", "(#licencias-de-naranjos)")
    pagina("licencias.html", "Licencias y aviso legal", "Licences and legal notice", cuerpo)


# ---------------------------------------------------------------- portada
def retoca_portada():
    p = D / "index.html"
    k = p.read_text()
    if "idioma.js" not in k:
        k = k.replace("</head>", '<script src="idioma.js"></script>\n</head>', 1)
        k = k.replace("onclick=\"document.body.classList.toggle('en')\"", 'onclick="cambiaIdioma()"')
        k = k.replace('<button class="idioma"', '<div class="portada-nav">'
                      '<a href="instalar.html"><span data-es>Instalar</span><span data-en>Install</span></a>'
                      '<a href="manual.html">Manual</a>'
                      '<a href="estado.html"><span data-es>Estado</span><span data-en>Status</span></a>'
                      '<a href="licencias.html"><span data-es>Licencias</span><span data-en>Licences</span></a></div>\n<button class="idioma"', 1)
        k = k.replace("</style>", """  .portada-nav { position: fixed; top: 1rem; left: 1rem; display: flex; gap: 1rem; z-index: 5; }
  .portada-nav a { text-decoration: none; color: var(--texto); }
  .portada-nav a:hover { color: var(--acento); }
</style>""", 1)
    # botones de descarga: a la guía de instalación
    k = re.sub(r'<a class="boton lleno" href="[^"]*" data-es>[^<]*</a>',
               '<a class="boton lleno" href="instalar.html" data-es>Instalar NaranjOS</a>', k, count=1)
    k = re.sub(r'<a class="boton lleno" href="[^"]*" data-en>[^<]*</a>',
               '<a class="boton lleno" href="instalar.html" data-en>Install NaranjOS</a>', k, count=1)
    # tarjeta del mar
    if "naranjos-mar" not in k:
        carta = """    <div class="carta"><b data-es>Para quien navega</b><b data-en>For sailors</b>
<span data-es>Viento, rachas, olas, periodo y mareas de tus lugares en la terminal, la barra y una página con gráficas (<code>naranjos-mar</code>). Datos de Open-Meteo, orientativos.</span>
<span data-en>Wind, gusts, waves, period and tides for your spots in the terminal, the bar and a page with charts (<code>naranjos-mar</code>). Open-Meteo data, indicative only.</span></div>
"""
        marca = '    <div class="carta"><b data-es>Hecho desde cero</b>'
        if marca in k:
            k = k.replace(marca, carta + marca, 1)
        else:
            k = re.sub(r'(<div class="carta">\s*<b data-es>Hecho desde cero</b>)', carta + r'\1', k, count=1)
    p.write_text(k)


(D / "estilo.css").write_text(CSS.strip() + "\n")
(D / "idioma.js").write_text(JS.strip() + "\n")
pagina_instalar()
pagina_estado()
pagina_manual()
pagina_licencias()
retoca_portada()
print("web: docs/ al día")
