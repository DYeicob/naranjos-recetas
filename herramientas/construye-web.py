#!/usr/bin/env python3
# NaranjOS · construye la web de documentación en docs/ (GitHub Pages: rama main, carpeta /docs)
#   python3 herramientas/construye-web.py        (desde la raíz del repositorio)
# Páginas: instalar, estado, manual (es/en), licencias. La portada, estilo.css, idioma.js, img/ y fuentes/ son ficheros fijos de docs/.
# Se puede repetir: da siempre el mismo resultado.
import pathlib, sys
import markdown

R = pathlib.Path(".")
D = R / "docs"
D.mkdir(exist_ok=True)
GH = "https://github.com/DYeicob/naranjos-recetas"
FPR = "24D2 0F18 D4A5 1E6B 5222 A5A2 FCCC 1B88 ED99 63AD"
VER = "0.1"
ISO = "naranjos-%s-x86_64.iso" % VER

PAGINAS = [("index.html", "Inicio", "Home"), ("instalar.html", "Instalar", "Install"), ("manual.html", "Manual", "Manual"),
           ("estado.html", "Estado", "Status"), ("licencias.html", "Licencias", "Licences")]


def nav(activa):
    h = '<a class="saltar" href="#contenido"><span data-es>Ir al contenido</span><span data-en>Skip to content</span></a>'
    h += '<nav><a class="marca" href="index.html"><img src="img/logo-64.png" alt="" width="28" height="28">NaranjOS</a>'
    for f, es, en in PAGINAS:
        c = ' class="activa"' if f == activa else ""
        h += '<a%s href="%s"><span data-es>%s</span><span data-en>%s</span></a>' % (c, f, es, en)
    h += '<a href="%s" rel="noopener">GitHub</a>' % GH
    h += '<button type="button" onclick="cambiaIdioma()" aria-label="Idioma / Language">ES / EN</button></nav>'
    return h


def pagina(nombre, titulo_es, titulo_en, cuerpo, activa=None, clase="", lang="es"):
    # el manual en inglés fija su idioma
    cuerpo_attr = ' class="en" data-idioma-fijo' if lang == "en" else ''
    html = """<!DOCTYPE html>
<html lang="%s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s — NaranjOS</title>
<link rel="icon" href="img/logo-64.png" type="image/png">
<meta name="theme-color" content="#17130f">
<link rel="stylesheet" href="estilo.css">
<script src="idioma.js"></script>
</head>
<body%s>
%s
<main id="contenido" class="texto%s">
%s
</main>
<footer><p><span data-es>NaranjOS es software libre. Código en <a href="https://github.com/DYeicob/naranjos-recetas">GitHub</a>, arte CC BY-SA 4.0.</span><span data-en>NaranjOS is free software. Code on <a href="https://github.com/DYeicob/naranjos-recetas">GitHub</a>, artwork CC BY-SA 4.0.</span> <a href="licencias.html"><span data-es>Licencias y aviso legal</span><span data-en>Licences and legal notice</span></a></p></footer>
</body>
</html>
""" % (lang, titulo_es, cuerpo_attr, nav(activa or nombre), (" " + clase) if clase else "", cuerpo)
    (D / nombre).write_text(html)


def md(texto):
    return markdown.markdown(texto, extensions=["tables", "fenced_code", "toc", "sane_lists"])


# ---------------------------------------------------------------- instalar
def es_en(es, en):
    return '<div data-es>\n%s\n</div>\n<div data-en>\n%s\n</div>' % (md(es), md(en))


def pagina_instalar():
    partes = []
    partes.append("""<h1><span data-es>Instalar</span><span data-en>Install</span> Naranj<span>OS</span></h1>""")
    partes.append(es_en("""Esta guía va de la descarga al primer arranque. NaranjOS %s «Semilla» es la primera versión pública: léela entera antes de tocar tu disco.

<div class="aviso">Instalar NaranjOS puede <b>borrar datos</b>. El instalador te lo avisa antes y te pide escribir <code>SI</code>, pero haz una copia de lo importante antes de empezar.</div>""" % VER,
                        """This guide goes from the download to the first boot. NaranjOS %s "Semilla" is the first public release: read it all before touching your disk.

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

La versión actual aparece marcada como **Latest** en esa página.""" % (GH, ISO, ISO, ISO, ISO[:-4]),
                                      """## Download

Go to the [Releases](%s/releases) page and download these files from the NaranjOS release:

- `%s` — the system image (about 1.8 GB).
- `%s.sha256` — its checksum.
- `%s.sha256.asc` — the signature of that checksum.
- `%s.paquetes.tsv` — list of packages with their licences (optional).

The current version is marked **Latest** on that page.""" % (GH, ISO, ISO, ISO, ISO[:-4])) + "</div>")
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
- El instalador está en **17 idiomas** (los puedes ver en el menú de idioma del principio).
- Antes de borrar nada te lo dice y tienes que escribir `SI`.
- Con Secure Boot, el instalador crea una **clave propia de tu equipo** (MOK). Puede que, al arrancar por primera vez, el equipo te pida confirmarla: sigue las indicaciones de la pantalla.

### Si ya tienes Windows o Ubuntu

- **Windows con BitLocker** (viene activado en muchos portátiles con Windows 11): guarda antes tu clave de recuperación en [aka.ms/myrecoverykey](https://aka.ms/myrecoverykey). NaranjOS no toca ese disco, pero al cambiar el arranque Windows puede pedirte la clave la primera vez que lo inicies. En nuestras pruebas arrancó sin pedirla, pero no podemos asegurar que pase en todos los equipos.
- **Hacer sitio:** reduce el volumen desde Windows («Administración de discos»). Linux no puede reducir un disco con BitLocker.
- **El menú de arranque** de NaranjOS enseña NaranjOS, Windows y Ubuntu si los encuentra, estén en el disco que estén. Otras distribuciones de Linux no salen en ese menú: arráncalas desde el menú de arranque de tu equipo (suele ser F12, F11 o Esc al encender).""",
                                      """## Install

In the live session press **Super + Space** (Super is the Windows key) and choose **"Instalar NaranjOS"** (Install NaranjOS).

- You can install on **the whole disk** or in **the free space** of a disk, next to Windows or another Linux.
- The system is **encrypted** (LUKS2) and uses Btrfs, with system "snapshots" to go back.
- The installer is in **17 languages** (see the language menu at the start).
- It tells you before erasing anything and you must type `SI` (yes).
- With Secure Boot, the installer creates a **key of your own** for your computer (MOK). On the first boot the computer may ask you to confirm it: follow the on-screen instructions.

### If you already have Windows or Ubuntu

- **Windows with BitLocker** (it is on by default on many Windows 11 laptops): save your recovery key first at [aka.ms/myrecoverykey](https://aka.ms/myrecoverykey). NaranjOS does not touch that disk, but when the boot setup changes Windows may ask for the key the first time you start it. In our tests it booted without asking, but we cannot promise that on every computer.
- **Making room:** shrink the volume from Windows ("Disk Management"). Linux cannot shrink a BitLocker disk.
- **The boot menu** of NaranjOS lists NaranjOS, Windows and Ubuntu if it finds them, whichever disk they are on. Other Linux distributions are not in that menu: start them from your computer's boot menu (usually F12, F11 or Esc at power-on).""") + "</div>")
    partes.append('<div class="paso">' + es_en("""## Primer arranque

1. Entra con tu usuario y tu contraseña.
2. **Super + Enter** abre una terminal; **Super + H** abre el [manual](manual.html).
3. Actualiza el sistema con `zumo actualiza`. Antes de cada actualización se hace una foto del sistema.
4. Instala programas con `zumo instala firefox`: busca en NaranjOS y en Flathub. También puedes hacer doble clic en un `.deb` o un `.AppImage`, o abrir las apps recomendadas con **Super + Mayús + A** (más en el manual, apartado 8).""",
                                      """## First boot

1. Sign in with your user name and password.
2. **Super + Enter** opens a terminal; **Super + H** opens the [manual](manual.html).
3. Update the system with `zumo actualiza`. A system snapshot is taken before every update.
4. Install programs with `zumo instala firefox`: it searches NaranjOS and Flathub. You can also double-click a `.deb` or an `.AppImage`, or open the recommended apps with **Super + Shift + A** (more in the manual, section 8).""") + "</div>")
    partes.append(es_en("""## Si algo no va

Mira el apartado 23, «Problemas frecuentes», del [manual](manual.html) (también [en PDF](naranjos-manual.pdf)) y cuéntanos qué te ha pasado en [GitHub](%s/issues), con el modelo de tu equipo. Mira también la página de [estado](estado.html): ahí está lo que todavía no funciona o no se ha probado.""" % GH,
                        """## If something goes wrong

See "Common problems" (section 23) in the [manual](manual-en.html) (also [as a PDF](naranjos-manual-en.pdf)) and tell us what happened on [GitHub](%s/issues), with your computer's model. Also check the [status](estado.html) page: it lists what does not work yet or has not been tested.""" % GH))
    pagina("instalar.html", "Instalar", "Install", "\n".join(partes), clase="pasos")


# ---------------------------------------------------------------- estado
def pagina_estado():
    es = """# Estado de NaranjOS %s «Semilla»

Lo que ya funciona, lo que no se ha probado y lo que falta, sin adornos.

## Lo que funciona

- El sistema instalado se usa a diario en el portátil del autor: escritorio Hyprland, temas, fotos del sistema, `zumo`, seguridad (`peel`), hibernación, escritura en chino (pinyin, Cangjie y Zhuyin), japonés y coreano, y el tiempo y el mar en la barra.
- La imagen ISO (sesión en vivo, instalador en 17 idiomas, instalación en el espacio libre, Flathub, consola de IA) está probada en **QEMU**; también se han probado sistemas instalados en francés y japonés.
- El repositorio de paquetes está publicado y firmado; el código fuente de todo, también.
- Instalar programas con `zumo instala`: del repositorio, de Flathub, o desde un `.deb`, un `.AppImage` o un `.flatpakref` (también con doble clic).

## Lo que aún no se ha probado

- **La ISO desde un USB en un PC real.** Es lo principal que falta: instálala con cuidado y cuéntanos qué tal.
- **Dos monitores** con los escritorios separados por monitor.
- **Instalar `.deb` y AppImage de cualquier programa:** se ha probado la instalación de VS Code; que cada programa arranque depende de las librerías que traiga o le falten.
- **Steam y los juegos:** el controlador de NVIDIA se ha probado en el portátil del autor (Intel + NVIDIA), pero Steam y los juegos aún no se han probado a fondo.
- **Copias de seguridad con restic y rsync, y NTFS con ntfs-3g:** recetas nuevas, aún sin usar a fondo.
- **Windows o Ubuntu en otro disco** distinto al de NaranjOS: salen en el menú de arranque, pero solo se ha probado con discos simulados, no con un PC real.
- **Otros Linux** (Debian, Fedora…): no salen en el menú de NaranjOS; se arrancan desde el menú de arranque del equipo.
- Hibernar con mucha memoria en uso: hace falta un archivo de hibernación tan grande como la memoria.

## Lo que falta

- **Revisión de las traducciones:** NaranjOS está en 17 idiomas (español, inglés, gallego, catalán, euskera, portugués de Portugal y de Brasil, francés, alemán, italiano, neerlandés, polaco, ruso, ucraniano, japonés, chino y coreano), pero salvo el gallego aún no las ha revisado un hablante nativo: habrá erratas. El manual y los atajos solo están en español e inglés.
- **Teclado ruso y ucraniano:** el instalador los deja con teclado inglés; la disposición cirílica se añade después.
- **Instalación rápida:** copiar el sistema al disco tarda unos minutos.
- **Impresoras y escáneres:** aún no hay servicio de impresión ni de escaneo.
- **Programas de Windows:** no hay Wine en el sistema; con Steam Play (Proton), Bottles o Lutris, de Flathub, se pueden probar (el manual lo explica).
- **Solo x86_64 con UEFI:** no hay versión para ARM ni para Apple Silicon, ni para BIOS antigua.

## Importante

- Es una primera versión y se ofrece **sin garantía**. Haz una copia de lo importante antes de instalarla.
- Los datos del tiempo y del mar vienen de [Open-Meteo](https://open-meteo.com) (CC BY 4.0) y son **orientativos**: las mareas y las corrientes tienen una resolución de unos 8 km y no sustituyen al parte oficial ni al almanaque náutico.
- Cualquier cosa que pida una cuenta o dinero queda fuera, por decisión del proyecto.""" % VER
    en = """# NaranjOS %s "Semilla" status

What works, what has not been tested and what is missing, plainly.

## What works

- The installed system is used daily on the author's laptop: Hyprland desktop, themes, system snapshots, `zumo`, security (`peel`), hibernation, typing in Chinese (Pinyin, Cangjie and Zhuyin), Japanese and Korean, and weather and sea conditions in the bar.
- The ISO image (live session, installer in 17 languages, install into free space, Flathub, AI console) has been tested in **QEMU**; installed systems in French and Japanese have been tested too.
- The package repository is published and signed; so is the source code of everything.
- Installing programs with `zumo instala`: from the repository, from Flathub, or from a `.deb`, an `.AppImage` or a `.flatpakref` (also by double-click).

## What has not been tested yet

- **The ISO from a USB stick on a real PC.** This is the main gap: install it with care and tell us how it went.
- **Two monitors** with per-monitor workspaces.
- **Installing `.deb` and AppImage files of any program:** installing VS Code has been tested; whether each program starts depends on the libraries it brings or lacks.
- **Steam and games:** the NVIDIA driver has been tested on the author's laptop (Intel + NVIDIA), but Steam and games have not been tested in depth yet.
- **Backups with restic and rsync, and NTFS with ntfs-3g:** new recipes, not yet used in depth.
- **Windows or Ubuntu on another disk** than NaranjOS: they appear in the boot menu, but this has only been tested with simulated disks, not on a real PC.
- **Other Linux distributions** (Debian, Fedora…): they are not in the NaranjOS boot menu; start them from the computer's boot menu.
- Hibernating with a lot of memory in use: the hibernation file needs to be as big as the memory.

## What is missing

- **Translation review:** NaranjOS is in 17 languages (Spanish, English, Galician, Catalan, Basque, Portuguese (Portugal and Brazil), French, German, Italian, Dutch, Polish, Russian, Ukrainian, Japanese, Chinese and Korean), but except for Galician no native speaker has reviewed them yet: expect typos. The manual and the shortcuts are only in Spanish and English.
- **Russian and Ukrainian keyboards:** the installer leaves them on the US English keyboard; the Cyrillic layout is added afterwards.
- **Fast install:** copying the system to disk takes a few minutes.
- **Printers and scanners:** there is no printing or scanning service yet.
- **Windows programs:** there is no Wine in the system; Steam Play (Proton), Bottles or Lutris, from Flathub, can be tried (the manual explains how).
- **x86_64 with UEFI only:** no ARM or Apple Silicon version, and no old-BIOS support.

## Important

- This is a first release and is offered **without warranty**. Back up anything important before installing it.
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
        pdf = ("naranjos-manual.pdf", "Descargar el manual en PDF") if lang == "es" else ("naranjos-manual-en.pdf", "Download the manual as a PDF")
        cuerpo = '<p><a href="%s">%s</a> · <a class="boton-pdf" href="%s">%s</a></p>\n' % (otra[0], otra[1], pdf[0], pdf[1]) + cuerpo
        html = cuerpo
        # el manual tiene su idioma: la página fija el idioma de la interfaz de ese manual
        pagina(salida, titulo, titulo, html, activa="manual.html", lang=lang)


# ---------------------------------------------------------------- licencias
def pagina_licencias():
    aviso = (R / "AVISO-LEGAL.md").read_text()
    lic = (R / "LICENCIAS.md").read_text()
    nota = """> *Web:* letra Bricolage Grotesque y JetBrains Mono, ambas con licencia SIL Open Font License 1.1.
>
> *English:* NaranjOS is free software made of other projects' free software, each under its own licence. The recipes and NaranjOS tools are GPL-3.0-or-later; the artwork is CC BY-SA 4.0. Source code of every package is in the [`naranjos-fuentes` release](%s/releases/tag/naranjos-fuentes). The logo and wallpapers are AI-generated and offered under the same licence; the cursor is Bibata Modern recoloured (GPL-3.0-or-later). NaranjOS comes with no warranty of any kind. The legal text below is in Spanish.

""" % GH
    cuerpo = md(nota + aviso) + "<hr>\n" + md(lic)
    cuerpo = cuerpo.replace("(LICENCIAS.md)", "(#licencias-de-naranjos)")
    pagina("licencias.html", "Licencias y aviso legal", "Licences and legal notice", cuerpo)


pagina_instalar()
pagina_estado()
pagina_manual()
pagina_licencias()
print("web: docs/ al día")
