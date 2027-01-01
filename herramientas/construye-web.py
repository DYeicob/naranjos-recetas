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
           ("preguntas.html", "Preguntas", "Questions"), ("novedades.html", "Novedades", "News"),
           ("estado.html", "Estado", "Status"), ("privacidad.html", "Privacidad", "Privacy"),
           ("licencias.html", "Licencias", "Licences")]


PIE = '<footer class="pie">\n  <div class="pie-rejilla">\n    <div class="pie-marca">\n      <a class="marca" href="index.html"><img src="img/logo-64.png" alt="" width="32" height="32">NaranjOS</a>\n      <p><span data-es>Un Linux hecho desde cero, pieza a pieza. Software libre, sin telemetría.</span><span data-en>A Linux built from scratch, piece by piece. Free software, no telemetry.</span></p>\n    </div>\n    <div class="pie-col"><p class="pie-t"><span data-es>Proyecto</span><span data-en>Project</span></p>\n      <a href="instalar.html"><span data-es>Instalar</span><span data-en>Install</span></a>\n      <a href="manual.html">Manual</a>\n      <a href="preguntas.html"><span data-es>Preguntas</span><span data-en>Questions</span></a>\n      <a href="novedades.html"><span data-es>Novedades</span><span data-en>News</span></a></div>\n    <div class="pie-col"><p class="pie-t"><span data-es>Transparencia</span><span data-en>Transparency</span></p>\n      <a href="estado.html"><span data-es>Estado</span><span data-en>Status</span></a>\n      <a href="privacidad.html"><span data-es>Privacidad</span><span data-en>Privacy</span></a>\n      <a href="licencias.html"><span data-es>Licencias y aviso legal</span><span data-en>Licences and legal notice</span></a>\n      <a href="https://github.com/DYeicob/naranjos-recetas/blob/main/SECURITY.md" rel="noopener"><span data-es>Seguridad</span><span data-en>Security</span></a></div>\n    <div class="pie-col"><p class="pie-t"><span data-es>Comunidad</span><span data-en>Community</span></p>\n      <a href="https://github.com/DYeicob/naranjos-recetas" rel="noopener"><span data-es>Código en GitHub</span><span data-en>Code on GitHub</span></a>\n      <a href="https://github.com/DYeicob/naranjos-recetas/blob/main/CONTRIBUTING.md" rel="noopener"><span data-es>Cómo colaborar</span><span data-en>How to contribute</span></a>\n      <a href="https://github.com/DYeicob/naranjos-recetas/issues" rel="noopener"><span data-es>Avisar de un fallo</span><span data-en>Report a bug</span></a></div>\n  </div>\n  <div class="pie-base"><span><span data-es>Código libre. Arte CC BY-SA 4.0.</span><span data-en>Free code. Artwork CC BY-SA 4.0.</span></span><span>NaranjOS 0.1 «Semilla»</span></div>\n</footer>'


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
<link rel="stylesheet" href="paginas.css">
<link rel="stylesheet" href="pulido.css">
<script>document.documentElement.classList.add("js")</script>
<script src="idioma.js"></script>
<script src="comun.js" defer></script>
<script src="paginas.js" defer></script>
<script src="pulido.js" defer></script>
</head>
<body%s>
%s
<main id="contenido" class="texto%s">
%s
</main>
%s
</body>
</html>
""" % (lang, titulo_es, cuerpo_attr, nav(activa or nombre), (" " + clase) if clase else "", cuerpo, PIE)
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
- Secure Boot puede estar activado, pero la primera vez hay que registrar la clave de NaranjOS (4 pasos, en «Arrancar y probar»). Si prefieres no hacerlo, desactívalo en la BIOS.""",
                                      """## What you need

- An **x86_64 PC with UEFI** (old BIOS-only machines will not work).
- A **USB stick of 4 GB or more**. It is erased completely.
- **At least 25 GB free** on the disk where you will install.
- Internet, to update and to install apps from Flathub.
- Secure Boot can stay on, but the first time you must enrol the NaranjOS key (4 steps, under "Boot and try it"). If you would rather not, turn it off in the BIOS.""") + "</div>")
    partes.append('<div class="paso">' + es_en("""## Descargar

Ve a la página de [versiones (Releases)](%s/releases) y baja de la versión de NaranjOS estos ficheros:

- `%s` — la imagen del sistema (unos 2 GB).
- `%s.sha256` — su suma de comprobación.
- `%s.sha256.asc` — la firma de esa suma.
- `%s.paquetes.tsv` — lista de paquetes con su licencia (opcional).

La versión actual aparece marcada como **Latest** en esa página. Si ves otra llamada «NaranjOS 0.1 (pruebas)», es un ensayo: no la uses.""" % (GH, ISO, ISO, ISO, ISO[:-4]),
                                      """## Download

Go to the [Releases](%s/releases) page and download these files from the NaranjOS release:

- `%s` — the system image (about 2 GB).
- `%s.sha256` — its checksum.
- `%s.sha256.asc` — the signature of that checksum.
- `%s.paquetes.tsv` — list of packages with their licences (optional).

The current version is marked **Latest** on that page. If you see another one called "NaranjOS 0.1 (pruebas)", it is a rehearsal: do not use it.""" % (GH, ISO, ISO, ISO, ISO[:-4])) + "</div>")
    partes.append('<div class="paso">' + es_en("""## Comprobar que la descarga es buena

En la carpeta donde guardaste los ficheros:

```
sha256sum -c %s.sha256
```

Debe decir `OK`. Después, comprueba que la suma está firmada por NaranjOS:

```
curl -fsSL "https://keyserver.ubuntu.com/pks/lookup?op=get&search=0x24D20F18D4A51E6B5222A5A2FCCC1B88ED9963AD" | gpg --import
gpg --fingerprint 24D20F18D4A51E6B5222A5A2FCCC1B88ED9963AD
gpg --verify %s.sha256.asc
```

La huella de la clave de NaranjOS es:

```
%s
```

Si la huella es otra o la comprobación falla, **no uses esa imagen**.

La clave se baja de un keyserver, que es un sitio distinto de donde está la ISO: así, si alguien manipulara la Release, la comprobación fallaría. Está también en `keys.openpgp.org` y, si prefieres, en el repositorio (`claves/naranjos-packager.asc`), pero compara siempre la huella.

**En Windows** (PowerShell, en la carpeta de los ficheros). La suma:

```
Get-FileHash %s -Algorithm SHA256
Get-Content %s.sha256
```

Los dos números tienen que ser iguales (Windows escribe las letras en mayúsculas; da igual). Para la firma hace falta GnuPG para Windows ([Gpg4win](https://www.gpg4win.org)). Con él instalado, en PowerShell escribe `curl.exe` (con el `.exe`; `curl` a secas es otra orden y falla):

```
curl.exe -fsSL "https://keyserver.ubuntu.com/pks/lookup?op=get&search=0x24D20F18D4A51E6B5222A5A2FCCC1B88ED9963AD" -o naranjos.asc
gpg --import naranjos.asc
gpg --fingerprint 24D20F18D4A51E6B5222A5A2FCCC1B88ED9963AD
gpg --verify %s.sha256.asc
```""" % (ISO, ISO, FPR, ISO, ISO, ISO),
                                      """## Check that the download is good

In the folder where you saved the files:

```
sha256sum -c %s.sha256
```

It must say `OK`. Then check that the checksum is signed by NaranjOS:

```
curl -fsSL "https://keyserver.ubuntu.com/pks/lookup?op=get&search=0x24D20F18D4A51E6B5222A5A2FCCC1B88ED9963AD" | gpg --import
gpg --fingerprint 24D20F18D4A51E6B5222A5A2FCCC1B88ED9963AD
gpg --verify %s.sha256.asc
```

The NaranjOS key fingerprint is:

```
%s
```

If the fingerprint differs or the check fails, **do not use that image**.

The key comes from a keyserver, which is a different place from where the ISO is hosted: if someone tampered with the Release, the check would fail. It is also on `keys.openpgp.org` and, if you prefer, in the repository (`claves/naranjos-packager.asc`), but always compare the fingerprint.

**On Windows** (PowerShell, in the folder with the files). The checksum:

```
Get-FileHash %s -Algorithm SHA256
Get-Content %s.sha256
```

Both numbers must be the same (Windows writes the letters in capitals; that does not matter). The signature needs GnuPG for Windows ([Gpg4win](https://www.gpg4win.org)). With it installed, in PowerShell type `curl.exe` (with the `.exe`; plain `curl` is a different command and fails):

```
curl.exe -fsSL "https://keyserver.ubuntu.com/pks/lookup?op=get&search=0x24D20F18D4A51E6B5222A5A2FCCC1B88ED9963AD" -o naranjos.asc
gpg --import naranjos.asc
gpg --fingerprint 24D20F18D4A51E6B5222A5A2FCCC1B88ED9963AD
gpg --verify %s.sha256.asc
```""" % (ISO, ISO, FPR, ISO, ISO, ISO)) + "</div>")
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

Es una sesión en vivo: funciona en la memoria y **no se guarda nada**. Sirve para ver si tu teclado, tu WiFi y tu pantalla van bien antes de instalar.

**Si tu equipo tiene Secure Boot activado**, la primera vez sale una pantalla azul, en inglés, con «Verification failed: (0x1A) Security Violation». No es un error: es el equipo pidiéndote que confíes en la clave de NaranjOS. Haz esto, en orden:

1. Pulsa **Enter** en esa pantalla.
2. Cuando diga «Press any key to perform MOK management», pulsa una tecla enseguida (hay unos 10 segundos).
3. Elige «Enroll key from disk», luego la unidad de NaranjOS (el USB) y el fichero `NARANJOS-MOK.der`.
4. Elige «Continue», «Yes» y «Reboot».

Después arranca con normalidad. Solo hay que hacerlo una vez. Si no quieres registrar la clave, desactiva Secure Boot en la BIOS. Estos mismos pasos vienen en el fichero `LEEME.txt` de la ISO.

**Si en vez del escritorio te sale una pantalla de inicio de sesión** (la sesión en vivo no tiene usuario ni contraseña): el escritorio no ha podido arrancar, casi siempre por los gráficos. La imagen más reciente lo vuelve a intentar con gráficos por software y, si tampoco puede, te deja en una terminal; en ella escribe `naranjos-instala` para instalar sin escritorio. Con la primera imagen (15 de diciembre) no ocurre eso. Para llegar a una terminal: en el menú de arranque (el negro y naranja) pulsa `e` sobre «Probar NaranjOS», añade `systemd.debug-shell=1` al final de la línea que empieza por `linux`, pulsa `Ctrl + X` y, cuando salga el login, `Ctrl + Alt + F9`; después `su - naranjos` y `naranjos-instala`.

**En una máquina virtual:** la imagen se ha probado en QEMU y en VirtualBox 7.2. En VirtualBox crea la máquina de tipo **Linux**, versión «Other Linux (64-bit)», con **2 CPU o más**, **4 GB de RAM**, un **disco de 30 GB o más**, marca «Habilitar EFI», controlador gráfico **VMSVGA con 128 MB** y «Habilitar aceleración 3D»; sin ella Hyprland no arrancó en la primera prueba. En VirtualBox la pantalla puede salir demasiado grande (escala 2) y el fondo de pantalla puede no aparecer: lo estamos revisando. En el PC donde se desarrolla NaranjOS no ocurre.""",
                                      """## Boot and try it

Boot the PC from the USB stick (usually a key such as F12, F9 or Esc at power-on) and choose **"Probar NaranjOS"** (Try NaranjOS).

It is a live session: it runs from memory and **nothing is saved**. Use it to check that your keyboard, WiFi and screen work before installing.

**If your computer has Secure Boot on**, the first time a blue screen appears, in English, with "Verification failed: (0x1A) Security Violation". It is not an error: the computer is asking you to trust the NaranjOS key. Do this, in order:

1. Press **Enter** on that screen.
2. When it says "Press any key to perform MOK management", press a key right away (you have about 10 seconds).
3. Choose "Enroll key from disk", then the NaranjOS drive (the USB stick) and the file `NARANJOS-MOK.der`.
4. Choose "Continue", "Yes" and "Reboot".

After that it boots normally. You only do this once. If you would rather not enrol the key, turn Secure Boot off in the BIOS. The same steps are in the `LEEME.txt` file on the ISO.

**If you get a login screen instead of the desktop** (the live session has no user name or password): the desktop could not start, almost always because of the graphics. The latest image tries again with software graphics and, if that fails too, leaves you in a terminal; there type `naranjos-instala` to install without a desktop. The first image (15 December) does not do that. To reach a terminal: in the boot menu (the black and orange one) press `e` on "Probar NaranjOS", add `systemd.debug-shell=1` at the end of the line that starts with `linux`, press `Ctrl + X` and, when the login appears, `Ctrl + Alt + F9`; then `su - naranjos` and `naranjos-instala`.

**In a virtual machine:** the image has been tested in QEMU and in VirtualBox 7.2. In VirtualBox create the machine as type **Linux**, version "Other Linux (64-bit)", with **2 CPUs or more**, **4 GB of RAM**, a **disk of 30 GB or more**, tick "Enable EFI", the **VMSVGA graphics controller with 128 MB** and "Enable 3D acceleration"; without it Hyprland did not start in the first test. In VirtualBox the screen may look too big (scale 2) and the wallpaper may not appear: we are looking into it. On the PC where NaranjOS is developed it does not happen.""") + "</div>")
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
3. Actualiza el sistema con `zumo actualiza`. Antes de cada actualización se hace una foto del sistema. **No te lo saltes:** la imagen ISO puede ser más antigua que el sistema actual y esto trae lo nuevo (también el manual).
4. Instala programas con `zumo instala firefox`: busca en NaranjOS y en Flathub. También puedes hacer doble clic en un `.deb` o un `.AppImage`, o abrir las apps recomendadas con **Super + Mayús + A** (más en el manual, apartado 8).""",
                                      """## First boot

1. Sign in with your user name and password.
2. **Super + Enter** opens a terminal; **Super + H** opens the [manual](manual.html).
3. Update the system with `zumo actualiza`. A system snapshot is taken before every update. **Do not skip it:** the ISO image may be older than the current system and this brings what is new (the manual too).
4. Install programs with `zumo instala firefox`: it searches NaranjOS and Flathub. You can also double-click a `.deb` or an `.AppImage`, or open the recommended apps with **Super + Shift + A** (more in the manual, section 8).""") + "</div>")
    partes.append(es_en("""## Si algo no va

Mira el apartado 23, «Problemas frecuentes», del [manual](manual.html) (también [en PDF](naranjos-manual.pdf)) y cuéntanos qué te ha pasado en [GitHub](%s/issues), con el modelo de tu equipo. Mira también la página de [estado](estado.html): ahí está lo que todavía no funciona o no se ha probado.""" % GH,
                        """## If something goes wrong

See "Common problems" (section 23) in the [manual](manual-en.html) (also [as a PDF](naranjos-manual-en.pdf)) and tell us what happened on [GitHub](%s/issues), with your computer's model. Also check the [status](estado.html) page (and [privacy](privacidad.html) for what leaves your computer): it lists what does not work yet or has not been tested.""" % GH))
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
- **Imprimir:** probado con una impresora real, una Brother HL-1110 por USB (controlador `brlaser`).
- **Hibernar, consola de rescate y videollamadas:** probados en el portátil del autor el 8 de diciembre: hibernó y volvió a donde estaba; se llegó a la consola de rescate (`systemd.unit=rescue.target`); y una videollamada con Jitsi en Firefox con cámara, micrófono y compartir pantalla.
- **VirtualBox:** `zumo instala virtualbox`; probado el 9 de diciembre arrancando una máquina virtual de Debian. Sin *Extension Pack*, *Guest Additions* ni grabación de pantalla.
- **Bluetooth:** probado con unos cascos (Super + Ctrl + B para emparejar y Super + Ctrl + A para elegir la salida de sonido).
- **Salvapantallas animado y selector de fondos:** probados el 11 de diciembre en una máquina virtual (el huerto con luciérnagas, el letrero de NaranjOS y la galería de fondos).

## Lo que aún no se ha probado

- **La ISO desde un USB en un PC real.** Es lo principal que falta: instálala con cuidado y cuéntanos qué tal.
- **VirtualBox y VMware:** la ISO solo se ha probado en QEMU. En VirtualBox sin aceleración 3D el escritorio no arrancó con la primera imagen; la siguiente lo reintenta con gráficos por software y, si falla, deja una terminal con el instalador de texto. Pendiente de probar.
- **El salvapantallas en un equipo real:** que salga solo a los 2,5 minutos, en varios monitores y con el brillo bien. Si el vídeo no se reproduce, sale el letrero de la terminal.
- **Dos monitores** con los escritorios separados por monitor, y **proyectores**. **HDMI:** en el portátil del autor un monitor por HDMI no se detectó (el puerto cuelga de la NVIDIA); sigue pendiente de probar con otra pantalla (`naranjos hdmi` recoge los datos).
- **Instalar `.deb` y AppImage de cualquier programa:** se ha probado la instalación de VS Code; que cada programa arranque depende de las librerías que traiga o le falten.
- **Steam y los juegos:** el controlador de NVIDIA se ha probado en el portátil del autor (Intel + NVIDIA), pero Steam y los juegos aún no se han probado a fondo.
- **El asistente de voz (Super + A):** es nuevo y no se ha probado a fondo. Hace falta bajar sus modelos la primera vez (unos 5,6 GB en total).
- **Copias de seguridad con restic y rsync, y NTFS con ntfs-3g:** recetas nuevas, aún sin usar a fondo.
- **Cambiar la contraseña desde el modo de rescate o desde la sesión en vivo (`chroot`) y desinstalar NaranjOS junto a Windows:** el manual los explica, pero esos pasos salen de cómo instala NaranjOS y no se han ejecutado en un PC real (llegar a la consola de rescate sí se probó).
- **Windows o Ubuntu en otro disco** distinto al de NaranjOS: salen en el menú de arranque, pero solo se ha probado con discos simulados, no con un PC real.
- **Otros Linux** (Debian, Fedora…): no salen en el menú de NaranjOS; se arrancan desde el menú de arranque del equipo.
- Hibernar con mucha memoria en uso (más de unos 8 GB): hace falta un archivo de hibernación tan grande como la memoria y puede fallar.

## Lo que falta

- **Revisión de las traducciones:** NaranjOS está en 17 idiomas (español, inglés, gallego, catalán, euskera, portugués de Portugal y de Brasil, francés, alemán, italiano, neerlandés, polaco, ruso, ucraniano, japonés, chino y coreano), pero salvo el gallego aún no las ha revisado un hablante nativo: habrá erratas. El manual y los atajos solo están en español e inglés.
- **Teclado ruso y ucraniano:** el instalador los deja con teclado inglés; la disposición cirílica se añade después.
- **Instalación rápida:** copiar el sistema al disco tarda unos minutos.
- **Impresoras:** se pueden usar (paquete `naranjos-impresion`, apartado 15.1 del manual): las modernas (IPP) y muchas láser Brother (`brlaser`). **Probado con una Brother HL-1110 por USB** (`brlaser`); el resto de modelos, sin probar. Las HP (HPLIP), las Canon y otras con controlador propio aún no funcionan. Sin descubrimiento automático de impresoras de red (se añaden por IP). **Escáneres:** aún no hay servicio de escaneo.
- **Accesibilidad:** no hay lector de pantalla, lupa, teclado en pantalla ni ajuste del tamaño del cursor (sí hay texto más grande, escala, temas claros y menos animaciones: apartado 7.5 del manual).
- **Programas de Windows:** no hay Wine en el sistema; con Steam Play (Proton), Bottles o Lutris, de Flathub, se pueden probar (el manual lo explica).
- **Solo x86_64 con UEFI:** no hay versión para ARM ni para Apple Silicon, ni para BIOS antigua.

## Si vas a usarlo como tu sistema principal

1. **Prueba primero** la sesión en vivo desde el USB, sin instalar nada.
2. **No borres tu sistema actual** de golpe: instálalo en el espacio libre, junto a Windows u otro Linux, y cámbiate del todo cuando compruebes que te sirve.
3. **Comprueba lo que te importa** en la lista de arriba: escáner, accesibilidad, programas de Windows, juegos, tu impresora, programas de banco o de empresa.
4. **Nada más instalar, actualiza:** `zumo actualiza` (la imagen ISO puede ser más antigua que el sistema actual).
5. **Haz copias de seguridad** con restic o rsync (apartado 17 del manual) antes de confiar en él.
6. Si vienes de Windows o macOS, mira el apartado 3.1 del manual; para el día a día (Office, videollamadas, compartir pantalla), el 15.2.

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
- **Printing:** tested with a real printer, a Brother HL-1110 over USB (`brlaser` driver).
- **Hibernating, the rescue console and video calls:** tested on the author's laptop on 8 December: it hibernated and came back where it was; the rescue console was reached (`systemd.unit=rescue.target`); and a video call with Jitsi in Firefox with camera, microphone and screen sharing.
- **VirtualBox:** `zumo instala virtualbox`; tested on 9 December by starting a Debian virtual machine. No *Extension Pack*, *Guest Additions* or screen recording.
- **Bluetooth:** tested with headphones (Super + Ctrl + B to pair and Super + Ctrl + A to choose the sound output).
- **Animated screensaver and wallpaper picker:** tested on 11 December in a virtual machine (the orchard with fireflies, the NaranjOS sign and the wallpaper gallery).

## What has not been tested yet

- **The ISO from a USB stick on a real PC.** This is the main gap: install it with care and tell us how it went.
- **VirtualBox and VMware:** the ISO has only been tested in QEMU. In VirtualBox without 3D acceleration the desktop did not start with the first image; the next one retries with software graphics and, if that fails, leaves a terminal with the text installer. Still to be tested.
- **The screensaver on a real computer:** starting by itself after 2.5 minutes, on several monitors and with the brightness right. If the video cannot play, the terminal sign shows instead.
- **Two monitors** with per-monitor workspaces, and **projectors**. **HDMI:** on the author's laptop a monitor on HDMI was not detected (the port is wired to the NVIDIA card); it is still waiting to be tried with another screen (`naranjos hdmi` collects the data).
- **Installing `.deb` and AppImage files of any program:** installing VS Code has been tested; whether each program starts depends on the libraries it brings or lacks.
- **Steam and games:** the NVIDIA driver has been tested on the author's laptop (Intel + NVIDIA), but Steam and games have not been tested in depth yet.
- **The voice assistant (Super + A):** it is new and has not been tested in depth. It has to download its models the first time (about 5.6 GB in total).
- **Backups with restic and rsync, and NTFS with ntfs-3g:** new recipes, not yet used in depth.
- **Changing the password from rescue mode or from the live session (`chroot`) and uninstalling NaranjOS next to Windows:** the manual explains them, but those steps come from how NaranjOS installs and have not been run on a real PC (reaching the rescue console was tested).
- **Windows or Ubuntu on another disk** than NaranjOS: they appear in the boot menu, but this has only been tested with simulated disks, not on a real PC.
- **Other Linux distributions** (Debian, Fedora…): they are not in the NaranjOS boot menu; start them from the computer's boot menu.
- Hibernating with a lot of memory in use (more than about 8 GB): the hibernation file needs to be as big as the memory and it can fail.

## What is missing

- **Translation review:** NaranjOS is in 17 languages (Spanish, English, Galician, Catalan, Basque, Portuguese (Portugal and Brazil), French, German, Italian, Dutch, Polish, Russian, Ukrainian, Japanese, Chinese and Korean), but except for Galician no native speaker has reviewed them yet: expect typos. The manual and the shortcuts are only in Spanish and English.
- **Russian and Ukrainian keyboards:** the installer leaves them on the US English keyboard; the Cyrillic layout is added afterwards.
- **Fast install:** copying the system to disk takes a few minutes.
- **Printers:** they can be used (package `naranjos-impresion`, section 15.1 of the manual): modern ones (IPP) and many Brother lasers (`brlaser`). **Tested with a Brother HL-1110 over USB** (`brlaser`); other models, not tested. HP (HPLIP), Canon and other printers with their own driver do not work yet. Network printers are not discovered automatically (add them by IP). **Scanners:** there is no scanning service yet.
- **Accessibility:** there is no screen reader, magnifier, on-screen keyboard or cursor-size setting (there is bigger text, scaling, light themes and fewer animations: section 7.5 of the manual).
- **Windows programs:** there is no Wine in the system; Steam Play (Proton), Bottles or Lutris, from Flathub, can be tried (the manual explains how).
- **x86_64 with UEFI only:** no ARM or Apple Silicon version, and no old-BIOS support.

## If you want to use it as your main system

1. **Try it first** with the live session from the USB stick, without installing anything.
2. **Do not wipe your current system** straight away: install it in the free space, next to Windows or another Linux, and switch over completely once you have checked it suits you.
3. **Check what matters to you** in the list above: scanner, accessibility, Windows programs, games, your printer, bank or company programs.
4. **Update right after installing:** `zumo actualiza` (the ISO image may be older than the current system).
5. **Make backups** with restic or rsync (section 17 of the manual) before you rely on it.
6. If you come from Windows or macOS, see section 3.1 of the manual; for everyday use (Office, video calls, screen sharing), section 15.2.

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


# ---------------------------------------------------------------- preguntas y ayuda
def pagina_preguntas():
    es = """# Preguntas frecuentes y ayuda

Las dudas que más se repiten, con la respuesta corta y dónde está la larga. El [manual](manual.html) lo cuenta todo con detalle.

## Antes de instalar

### ¿Qué es NaranjOS y cuánto cuesta?
Es un sistema operativo Linux hecho desde cero, con un escritorio moderno (Hyprland), oscuro y con acentos naranja. Es **libre y gratis**, sin cuentas ni publicidad. Lo que pida una cuenta o dinero queda fuera, por decisión del proyecto.

### ¿Puedo usarlo como mi único sistema?
Es la primera versión (0.1 «Semilla») y se ofrece **sin garantía**. Se usa a diario en el portátil del autor, pero la imagen de instalación solo se ha probado en máquinas virtuales (QEMU), no en un PC real desde un USB. Haz una copia de lo importante antes de instalar y mira la página de [estado](estado.html): ahí está lo que falta (escáneres, accesibilidad, Wine…). Si algo de eso te importa mucho, instálalo junto a tu sistema actual en vez de borrarlo, y cámbiate del todo cuando compruebes que te sirve.

### ¿Funcionará en mi equipo?
Solo hay versión para PC de 64 bits (x86_64) con UEFI. No hay versión para ARM, para Apple Silicon ni para BIOS antigua. En máquinas virtuales la imagen está probada en QEMU; si usas VirtualBox, mira la página de [instalar](instalar.html).

### ¿Puedo tenerlo junto a Windows?
Sí: el instalador puede usar solo el espacio libre del disco y deja Windows como está. Si Windows tiene BitLocker, guarda antes su clave de recuperación (apartado 2.6 del manual). Para quitar NaranjOS más adelante, mira el apartado 2.7.

### ¿Envía datos míos? ¿Hay telemetría?
No hay telemetría ni cuentas. NaranjOS solo se conecta a Internet para la hora, el DNS cifrado, las actualizaciones, las firmas del antivirus y, si eliges una ciudad, el tiempo de la barra. El asistente de voz, si lo usas, descarga sus modelos (solo si aceptas) y consulta el tiempo si se lo pides. Tus ficheros, contraseñas y claves no se envían a ningún sitio. La lista completa, con cómo evitar cada conexión, está en [Privacidad](privacidad.html).

## Usarlo cada día

### ¿Cómo instalo programas?
`zumo instala <nombre>` busca en el repositorio de NaranjOS y en Flathub. Con **Super + Mayús + A** sale una lista de apps recomendadas, y un `.deb`, un `.AppImage` o un `.flatpakref` se instala con doble clic. El apartado 8.6 del manual dice qué programa usar para cada tarea.

### ¿Hay LibreOffice, Firefox, Steam, GIMP…?
Sí, desde Flathub (gratis y sin cuenta). Steam y los juegos todavía no se han probado a fondo en NaranjOS; el apartado 18 del manual explica la NVIDIA y los juegos.

### ¿Puedo ejecutar programas de Windows?
No hay Wine en el sistema. Se pueden probar con Steam Play (Proton), Bottles o Lutris, de Flathub, con una máquina virtual o con doble arranque (apartado 18).

### ¿Puedo imprimir o escanear?
Imprimir, sí (nuevo; probado con una Brother HL-1110, el resto de modelos sin probar): `zumo instala naranjos-impresion` y después `naranjos-impresoras añade-usb` o `naranjos-impresoras añade-red <IP>` (apartado 15.1 del manual). Funciona con las impresoras modernas, que no necesitan controlador (IPP), y con muchas láser Brother (HL-1110, HL-1200, DCP-7xxx, MFC-7xxx…) gracias al controlador `brlaser`. Otras marcas que exigen su propio controlador (HP con HPLIP, Canon…) aún no. Escanear, todavía no. Si tu impresora no funciona, guarda el documento como PDF y úsalo desde otro equipo.

### Vengo de Windows o macOS, ¿por dónde empiezo?
Prueba la sesión en vivo, instálalo junto a tu sistema actual y mira el apartado 3.1 del manual: trae la tabla de equivalencias (Word → LibreOffice, Photoshop → GIMP…), cómo traer tus ficheros, marcadores y contraseñas, y lo que no puedo prometerte (Adobe, Microsoft Office de escritorio, juegos con anti-trampas, AutoFirma y programas de banco).

### ¿Puedo hacer videollamadas y compartir pantalla?
Sí, desde el navegador (Meet, Jitsi, Teams, Zoom web…) y con programas como Discord, Signal o Telegram. NaranjOS trae el portal de pantalla de Wayland para compartir pantalla, pero **no se ha probado con cada servicio**; el apartado 15.2 del manual explica cómo comprobar la cámara y el sonido y qué hacer si algo no va.

### ¿Trae un asistente de voz?
Sí: **Super + A** abre a Savia, el asistente de NaranjOS. Funciona en tu equipo, sin nube ni cuentas: escribes o hablas y te contesta. Ningún modelo va en la imagen; la primera vez te pregunta antes de descargarlos (unos 5,6 GB en total). El audio y lo que le dices no salen de tu equipo. Los detalles están en el apartado 15.3 del [manual](manual.html).

### ¿Puedo abrir y editar documentos de Word, Excel y PowerPoint?
Con LibreOffice, sí (`.docx`, `.xlsx`, `.pptx`); en documentos muy trabajados el aspecto puede cambiar un poco, así que antes de entregar algo importante guárdalo también como PDF. Microsoft 365 y Google Docs funcionan en el navegador (apartado 15.2).

### ¿Cómo actualizo? ¿Tengo que reinstalar para una versión nueva?
No hay que reinstalar: `zumo actualiza` pone al día todo (kernel, escritorio, herramientas y apps), siempre con una foto del sistema antes (apartado 10). Si instalaste desde la imagen ISO, hazlo nada más instalar (apartado 2.8 del manual).

### Una actualización rompió algo, ¿cómo vuelvo atrás?
Reinicia, abre «Fotos de NaranjOS» en el menú de arranque y arranca la foto anterior. Las fotos **no incluyen tus ficheros** (`/home`): para eso hacen falta copias de seguridad (apartado 17).

### ¿Cómo hago copias de seguridad?
El apartado 17 explica `restic` (copias cifradas, con versiones) y `rsync`, y por qué las fotos del sistema no son una copia de seguridad.

## Si algo va mal

### Olvidé la contraseña
Hay dos. La **del disco** (la de antes del arranque) no se puede recuperar. La **de tu usuario** sí se puede cambiar con el modo de rescate (apartados 19.7 y 22.4 del manual).

### La hora, el idioma o el teclado están mal
La hora y el nombre del equipo, apartado 14.4; el idioma y el teclado, apartados 14.1 y 14.3.

### El touchpad o el brillo no hacen lo que espero
Apartado 13.5 del manual (portátiles).

### ¿Cómo dejo el equipo para venderlo o regalarlo?
`sudo naranjos-fabrica nuevo-dueno` lo deja como recién instalado y sin nada tuyo (apartado 10.3). **Borra tus ficheros**: haz antes una copia.

## Pedir ayuda y ayudar

### ¿Cómo cuento un error o pido ayuda?
En [GitHub](%s/issues), con el **modelo de tu equipo**, lo que hacías, lo que esperabas y lo que ha pasado (el mensaje de error, si lo hay). Antes, mira el apartado 23 del manual, «Problemas frecuentes». El proyecto no tiene otro canal de contacto por ahora.

### ¿Cómo puedo ayudar?
- **Probar la ISO en un PC real** desde un USB y contar qué tal: es lo que más falta.
- **Traducir:** NaranjOS está en 17 idiomas, pero salvo el gallego no los ha revisado un hablante nativo. La guía está en `/usr/share/doc/naranjos/traducir.md`.
- **Contar errores y pedir lo que echas en falta** (accesibilidad, impresión…).
- **Aportar recetas** de programas libres: el repositorio es público.

La guía completa está en [`CONTRIBUTING.md`](https://github.com/DYeicob/naranjos-recetas/blob/main/CONTRIBUTING.md). Para un fallo de **seguridad**, no uses una *issue* pública: sigue [`SECURITY.md`](https://github.com/DYeicob/naranjos-recetas/blob/main/SECURITY.md).""" % GH
    en = """# Frequently asked questions and help

The questions that come up most, with the short answer and where the long one is. The [manual](manual-en.html) covers everything in detail.

## Before installing

### What is NaranjOS and how much does it cost?
It is a Linux operating system built from scratch, with a modern desktop (Hyprland), dark with orange accents. It is **free software and free of charge**, with no accounts and no ads. Anything that needs an account or money is out, by project decision.

### Can I use it as my only system?
This is the first version (0.1 "Semilla") and is offered **without warranty**. It is used daily on the author's laptop, but the installation image has only been tested in virtual machines (QEMU), not on a real PC from a USB stick. Back up anything important before installing and check the [status](estado.html) page: it lists what is missing (scanners, accessibility, Wine…). If any of that matters a lot to you, install it next to your current system instead of wiping it, and switch over completely once you have checked it suits you.

### Will it work on my computer?
There is only a version for 64-bit PCs (x86_64) with UEFI. There is no ARM, Apple Silicon or old-BIOS version. In virtual machines the image is tested in QEMU; if you use VirtualBox, see the [install](instalar.html) page.

### Can I have it next to Windows?
Yes: the installer can use only the free space on the disk and leaves Windows as it is. If Windows has BitLocker, save its recovery key first (section 2.6 of the manual). To remove NaranjOS later, see section 2.7.

### Does it send my data? Is there telemetry?
There is no telemetry and there are no accounts. NaranjOS only connects to the Internet for the time, encrypted DNS, updates, antivirus signatures and, if you pick a city, the bar's weather. The voice assistant, if you use it, downloads its models (only if you accept) and checks the weather if you ask it to. Your files, passwords and keys are sent nowhere. The full list, with how to avoid each connection, is on the [Privacy](privacidad.html) page.

## Using it every day

### How do I install programs?
`zumo instala <name>` searches the NaranjOS repository and Flathub. **Super + Shift + A** shows a list of recommended apps, and a `.deb`, `.AppImage` or `.flatpakref` installs with a double-click. Section 8.6 of the manual says which program to use for each task.

### Are LibreOffice, Firefox, Steam, GIMP… available?
Yes, from Flathub (free, no account). Steam and games have not yet been tested in depth on NaranjOS; section 18 of the manual covers NVIDIA and games.

### Can I run Windows programs?
There is no Wine in the system. You can try Steam Play (Proton), Bottles or Lutris from Flathub, a virtual machine or dual boot (section 18).

### Can I print or scan?
Printing, yes (new; tested with a Brother HL-1110, other models not tested): `zumo install naranjos-impresion` and then `naranjos-impresoras añade-usb` or `naranjos-impresoras añade-red <IP>` (section 15.1 of the manual). It works with modern printers, which need no driver (IPP), and with many Brother lasers (HL-1110, HL-1200, DCP-7xxx, MFC-7xxx…) thanks to the `brlaser` driver. Other brands that require their own driver (HP with HPLIP, Canon…) do not work yet. Scanning, not yet. If your printer does not work, save the document as a PDF and use it from another computer.

### I come from Windows or macOS, where do I start?
Try the live session, install it next to your current system and read section 3.1 of the manual: it has the equivalents table (Word → LibreOffice, Photoshop → GIMP…), how to bring over your files, bookmarks and passwords, and what I cannot promise (Adobe, desktop Microsoft Office, games with anti-cheat, AutoFirma and bank programs).

### Can I make video calls and share my screen?
Yes, from the browser (Meet, Jitsi, Teams, Zoom web…) and with programs such as Discord, Signal or Telegram. NaranjOS ships the Wayland screen portal for screen sharing, but **it has not been tested with every service**; section 15.2 of the manual explains how to check the camera and sound and what to do if something does not work.

### Does it have a voice assistant?
Yes: **Super + A** opens Savia, the NaranjOS assistant. It runs on your computer, with no cloud and no accounts: you type or speak and it answers. No model is in the image; the first time it asks before downloading them (about 5.6 GB in total). The audio and what you say do not leave your computer. The details are in section 15.3 of the [manual](manual-en.html).

### Can I open and edit Word, Excel and PowerPoint documents?
With LibreOffice, yes (`.docx`, `.xlsx`, `.pptx`); in heavily worked documents the look may change a little, so before handing in something important save it as a PDF too. Microsoft 365 and Google Docs work in the browser (section 15.2).

### How do I update? Do I have to reinstall for a new version?
No reinstalling: `zumo actualiza` brings everything up to date (kernel, desktop, tools and apps), always with a system snapshot first (section 10). If you installed from the ISO image, do it right after installing (section 2.8 of the manual).

### An update broke something, how do I go back?
Restart, open "Fotos de NaranjOS" in the boot menu and boot the previous snapshot. Snapshots **do not include your files** (`/home`): for that you need backups (section 17).

### How do I make backups?
Section 17 explains `restic` (encrypted, versioned backups) and `rsync`, and why system snapshots are not a backup.

## If something goes wrong

### I forgot my password
There are two. The **disk** one (before boot) cannot be recovered. **Your user** one can be changed with rescue mode (sections 19.7 and 22.4 of the manual).

### The time, language or keyboard is wrong
Time and computer name, section 14.4; language and keyboard, sections 14.1 and 14.3.

### The touchpad or brightness does not do what I expect
Section 13.5 of the manual (laptops).

### How do I leave the computer to sell or give away?
`sudo naranjos-fabrica nuevo-dueno` leaves it as freshly installed and with nothing of yours (section 10.3). It **deletes your files**: make a backup first.

## Asking for help and helping

### How do I report a bug or ask for help?
On [GitHub](%s/issues), with your **computer's model**, what you were doing, what you expected and what happened (the error message, if any). First, see section 23 of the manual, "Common problems". The project has no other contact channel for now.

### How can I help?
- **Test the ISO on a real PC** from a USB stick and tell us how it went: it is what is missing most.
- **Translate:** NaranjOS is in 17 languages, but except for Galician no native speaker has reviewed them. The guide is in `/usr/share/doc/naranjos/traducir.md`.
- **Report bugs and ask for what you miss** (accessibility, printing…).
- **Contribute recipes** for free software: the repository is public.

The full guide is in [`CONTRIBUTING.md`](https://github.com/DYeicob/naranjos-recetas/blob/main/CONTRIBUTING.md). For a **security** problem, do not use a public issue: follow [`SECURITY.md`](https://github.com/DYeicob/naranjos-recetas/blob/main/SECURITY.md).""" % GH
    pagina("preguntas.html", "Preguntas frecuentes y ayuda", "Frequently asked questions and help", es_en(es, en))


# ---------------------------------------------------------------- novedades
def pagina_novedades():
    es = """# Novedades

Lo que ha cambiado en NaranjOS, de lo más nuevo a lo más antiguo. Quien ya tiene NaranjOS lo recibe todo con `zumo actualiza`; la imagen ISO se rehace solo para versiones nuevas.

## 30 de diciembre de 2026

- **Instalar, más claro.** A partir de la prueba de una persona nueva en VirtualBox: la página Instalar explica paso a paso el registro de la clave de Secure Boot (la pantalla azul de «Security Violation»), cómo comprobar la descarga desde Windows y qué ajustes poner en VirtualBox. Las cifras de la portada (493 paquetes, 7 temas) ya coinciden en todas partes.
- **El reloj de la pantalla de bloqueo ya no se para.** A veces se quedaba en un minuto fijo, sobre todo en máquinas virtuales: `hyprlock` perdía el aviso de que la hora nueva estaba lista. Lleva un parche propio. Además, al actualizar se aplican al momento los cambios del bloqueo automático, sin cerrar la sesión. Se recibe con `zumo actualiza`.
- **El bloqueo automático vuelve a funcionar con el salvapantallas.** Al abrirse, su propia ventana contaba como actividad y reiniciaba la cuenta, así que la sesión podía quedarse sin bloquear sola. Ahora se ignora ese falso despertar y el bloqueo salta a los 5 minutos con o sin salvapantallas. El letrero del salvapantallas de terminal ya lleva sus dos enes. Se recibe con `zumo actualiza`.
- **Pantalla de bloqueo más fiable en máquinas virtuales.** En VirtualBox la pantalla de bloqueo se quedaba parada tras unos minutos con la pantalla apagada: ahora, en una máquina virtual, la pantalla no se apaga sola, y el salvapantallas es el de la terminal (el de vídeo congelaba la máquina). En un PC real la pantalla tampoco se apaga del todo por inactividad: baja el brillo y vuelve al tocar una tecla o el ratón, porque en un portátil el apagado podía dejar el escritorio sin imagen hasta cerrar la sesión. Además, si la pantalla de bloqueo se cayera, Hyprland deja que otra la sustituya, y cualquier tecla o el ratón encienden una pantalla apagada. Se recibe con `zumo actualiza`.
- **El inicio de sesión ya respeta el idioma del sistema.** Otra configuración del arranque lo dejaba en inglés; ahora el lanzador lee siempre `/etc/locale.conf`. Y el aviso del disco cifrado se muestra en dos líneas (español e inglés) para que no se corte. Se reciben con `zumo actualiza`.
- **Inicio de sesión en tu idioma (ahora sí), manual en vivo y disco cifrado.** La pantalla de inicio de sesión sigue el idioma de `/etc/locale.conf` con un pequeño lanzador propio. El manual de la sesión en vivo (Super + H) se abre encima de la bienvenida en lugar de quedar tapado. Y el aviso del disco cifrado explica en español e inglés que hay que escribir la clave (no se ve al teclear). Se reciben con `zumo actualiza`.
- **La pantalla de inicio de sesión, en tu idioma.** Salía en inglés aunque el sistema estuviera en español: ahora `greetd` lee el idioma de `/etc/locale.conf` y el saludo, el usuario y la contraseña salen en el idioma del sistema. Se recibe con `zumo actualiza` y se nota al reiniciar.
- **Bloqueo de pantalla en máquinas virtuales (arreglo completo).** En VirtualBox y VMware la gráfica virtual no sirve para la pantalla de bloqueo: se bloqueaba pero no dejaba escribir la contraseña. Ahora NaranjOS la dibuja por software en esas máquinas (y en un PC real no cambia nada, sigue usando la tarjeta). El logo de la pantalla de bloqueo ya no sale cortado en pantallas de 800 píxeles de alto. Se recibe con `zumo actualiza`.
- **La pantalla de bloqueo en VirtualBox.** En una máquina virtual de VirtualBox la pantalla de bloqueo se caía y la sesión se quedaba abierta sin avisar. Ahora hace la captura por CPU, que allí sí funciona, y, si aun así no puede bloquear, te avisa con una notificación roja en vez de fallar en silencio. Se recibe con `zumo actualiza`.
- **Fondo de pantalla en VirtualBox y detalles del instalador.** En VirtualBox no se puede pintar el fondo de pantalla (ni `hyprpaper` ni `mpvpaper` pueden con la pantalla virtual): ahora queda el color liso del tema y ya no sale el aviso rojo de caída. En el PC donde se desarrolla NaranjOS el fondo funciona. El instalador ya no deja restos en la línea de progreso y mantiene la pantalla encendida desde que se abre, no solo al copiar. Se recibe con `zumo actualiza`.
- **ISO nueva con estos arreglos.** La imagen se ha rehecho e incluye todo lo de esta entrada. Su tamaño y su suma SHA256 están en la portada. Si ya descargaste la anterior, vuelve a descargar y comprueba la suma.
- **Arreglos tras la prueba de una persona nueva.** El manual (Super + H) vuelve a abrirse, también en equipos que excluyen la documentación. La ventana de bienvenida de la sesión en vivo sale otra vez. En pantallas pequeñas, como las de una máquina virtual, la escala se ajusta sola para que quepa todo. El instalador ya no apaga la pantalla mientras copia, enseña el porcentaje y el tiempo que falta, avisa del mínimo de la contraseña antes de escribirla y se cancela con Esc en el menú de idioma. Faltaban tres iconos en el menú de Super + Espacio. Quien ya tiene NaranjOS lo recibe con `zumo actualiza`.

## 24 de diciembre de 2026

- **Imagen ISO nueva.** La ISO de NaranjOS 0.1 se ha rehecho con todo lo publicado hasta hoy, Savia 0.1.6 incluida. Su tamaño y su suma SHA256 están en la portada, junto a la descarga. Si ya tienes NaranjOS no hace falta que la instales otra vez: `zumo actualiza`.
- **Savia 0.1.6: recordatorios, órdenes rápidas y memoria.** «Avísame dentro de 20 minutos» y el aviso sale aunque Savia esté cerrada. Órdenes que se cumplen al momento, sin el modelo: volumen, silencio, música, brillo, bloquear, la hora y abrir las aplicaciones de tu lista (apagar o reiniciar piden un «sí»). Y «recuerda que vivo en Sevilla», «¿qué recuerdas de mí?», «olvida lo de Sevilla»: solo guarda lo que le pides tú, nunca claves, y todo se queda en tu equipo. También se cierra limpio con Ctrl+C. Si ya tienes NaranjOS: `zumo actualiza`. Está en el apartado 15.3 del manual.
- **Las ventanas de los menús y la cámara** se colocan bien en cualquier pantalla (Hyprland 0.57 no admite porcentajes y las reglas usaban porcentajes).

## 22 de diciembre de 2026

- **El asistente se llama Savia y ahora tiene hoja:** arriba de su ventana (Super + A) se dibuja una hoja de venas luminosas que respira cuando espera, se enciende con tu voz cuando te escucha, manda un pulso de vena en vena cuando piensa y late al ritmo de su voz cuando habla. Si no la quieres: `naranjos-asistente --sin-logo`. En manos libres se despierta con «Oye», «Despierta», «Hey» o «Wake up» seguidos de «Savia» o «naranjos», en español y en inglés. La ventana de Super + A es ahora opaca y algo más grande, y tiene icono nuevo. Si ya tienes NaranjOS: `zumo actualiza`. Está en el apartado 15.3 del manual.

## 20 de diciembre de 2026

- **Un asistente de voz que funciona en tu equipo (Super + A):** escribes o hablas y te contesta, sin nube ni cuentas. Usa llama.cpp (Gemma 4 E4B), Whisper y Piper; sabe la hora, el tiempo y abrir webs. Ningún modelo va en la imagen: la primera vez te pregunta antes de descargarlos (unos 5,6 GB en total). Si ya tienes NaranjOS: `zumo instala naranjos-asistente`. Está en el apartado 15.3 del manual.
- **Las ventanas se abren donde estás:** `naranjos-ventanas`, que recordaba dónde estaba cada ventana, ahora es opcional (`naranjos-ventanas activa`) y nunca fija diálogos ni ventanas del sistema.
- **El chip de seguridad (TPM) queda al alcance de tu sesión:** los programas que lo necesitan ya pueden usarlo sin ser administrador.
- **Claves de servidores seguros:** `gpg --recv-keys` funciona por `hkps`, porque `dirmngr` usa los certificados del sistema.

## 14 de diciembre de 2026

- **El logo toma el color de tu tema:** la fruta del logo de la barra y de la pantalla de bloqueo se vuelve lima, limón, pomelo, sanguina o brisa según el tema. El del arranque, la ISO y los iconos sigue naranja, porque es la marca de NaranjOS. Los temas que crees tú usan el naranja.
- **Los 16 fondos cambian de color con el tema:** los nueve nuevos (del 08 al 16) ya se recolorean como los demás.
- **Web nueva:** la portada enseña NaranjOS por dentro con una rodaja que se despieza al bajar, deja probar `zumo` en una terminal simulada con el catálogo real y prepara la descarga con su suma SHA256. Las demás páginas tienen índice que sigue la lectura, buscador de preguntas, línea de tiempo en estas novedades y el estado por colores.
- **Arranque medido:** 11,2 s desde que pulsas el botón hasta el inicio de sesión en el portátil del autor (4,1 s son del firmware del equipo).

## 11 de diciembre de 2026

- **Salvapantallas animado:** a los 2,5 minutos sin tocar nada sale a pantalla completa un vídeo de NaranjOS en bucle: *Huerto con luciérnagas*, *Mar y velero* o *Seda naranja* (o el letrero de siempre en la terminal). Cualquier tecla o el ratón lo quitan. `naranjos-salvapantallas elige` los enseña con vista previa, `naranjos-salvapantallas tiempo 3` cambia cuándo sale, y puedes añadir tus propios vídeos en `~/.local/share/naranjos/salvapantallas/`.
- **Fondos nuevos (16 en total):** Seda, Atardecer en el huerto, Velero al atardecer, Cristal, Montañas, Dunas, Ciudad de noche, Cosmos y Azahar (claro), en todos los temas de color.
- **Elegir fondo:** `naranjos fondo` (o Super + Ctrl + Mayús + Espacio) abre una galería con vista previa; al cambiar de tema se queda el fondo que elegiste. Tus imágenes van en `~/.local/share/naranjos/fondos`.
- **Se quita el fondo de escritorio en movimiento:** lo animado ahora es el salvapantallas. Quien lo tuviera activo vuelve solo a la imagen (`naranjos-fondo-video apaga`).

## 9 de diciembre de 2026

- **VirtualBox 7.2:** `zumo instala virtualbox`. Trae su interfaz (Qt 6.8), los módulos del kernel ya compilados y firmados con la clave de tu equipo (funciona con Secure Boot) y el grupo `vboxusers` (`sudo usermod -aG vboxusers $USER` y volver a entrar). Probado con una máquina virtual de Debian. Sin *Extension Pack*, *Guest Additions* ni grabación de pantalla; si KVM está en uso hay que descargarlo (`sudo modprobe -r kvm_intel`). Manual, apartado 20.3.
- **Cascos Bluetooth:** guía en el apartado 12 del manual (probado con unos cascos), y una nota sobre proyectores y segundos monitores en el 7.4.

## 8 de diciembre de 2026

- **Probado en un equipo real:** hibernar, llegar a la consola de rescate y una videollamada con compartir pantalla (el manual y la página *Estado* ya lo dicen).
- **Documentación para el día a día:** tabla «Qué funciona y qué no» al principio del manual, «Después de instalar: actualiza» (2.8), «Si vienes de Windows o macOS» (3.1) y «Trabajar a diario: documentos, videollamadas y compartir pantalla» (15.2); en la web, una guía para quien lo quiera como sistema principal (página *Estado*) y preguntas nuevas.
- **Imprimir (nuevo; probado con una Brother HL-1110):** `zumo instala naranjos-impresion` trae CUPS, los filtros de impresión, Ghostscript e `ipp-usb`, y el ayudante `naranjos-impresoras` (`añade-usb`, `añade-red`, `prueba`…). Sin cuentas y sin buscar impresoras por la red (no hay mDNS): las modernas no necesitan controlador (IPP) y para muchas láser Brother (HL-1110…) va incluido `brlaser`. Los programas GTK ya enseñan tus impresoras en «Imprimir». Escáneres: aún no.

## 7 de diciembre de 2026

- **Privacidad, seguridad y colaboración:** nueva página de [Privacidad](privacidad.html) (todo lo que NaranjOS hace con Internet y cómo evitarlo), `SECURITY.md` (cómo avisar de un fallo de seguridad), `CONTRIBUTING.md` (cómo ayudar, con una receta de ejemplo) y un `README.md` nuevo que lleva a cada cosa. El manual gana el apartado 11.6 y enlaces a la web.
- **Manual más completo:** apartados nuevos sobre desinstalar NaranjOS, accesibilidad, qué programa usar para qué, restablecer el equipo, portátiles (touchpad, brillo, batería), fecha y hora, contraseña olvidada y modo de rescate. Esta web estrena las páginas de preguntas frecuentes y de novedades.
- **Manual de 25 capítulos** (español e inglés, con PDF): discos y USB, copias de seguridad, juegos y NVIDIA, y cuentas y contraseñas.
- **Programas nuevos:** `ntfs-3g` (herramientas para discos de Windows), `rsync` (copiar carpetas) y `restic` (copias de seguridad cifradas).
- **Manual completo en la web** y en PDF, con la guía de instalación al día.
- **`naranjos-instala-app`:** instala programas desde el repositorio, Flathub, un `.deb`, un `.AppImage` o un `.flatpakref`, con doble clic. `zumo` pasa a la versión 0.4.0.
- **La ISO nueva** trae `xdg-utils` (los programas abren enlaces y ficheros) y un fondo de pantalla que se ve también en máquinas virtuales sin 3D, sin el aviso rojo de antes.
- **Permisos del arranque** y tema dentro de las apps Flatpak (`naranjos-tema flatpak`).

## 5 de diciembre de 2026

- **La imagen ISO se sustituyó** por una con una comprobación de privacidad más estricta: no lleva datos del equipo que la hizo.

## 4 de diciembre de 2026

- **NaranjOS 0.1 «Semilla»:** primera versión pública. Escritorio Hyprland con siete temas cítricos, `zumo`, fotos del sistema, seguridad con `peel`, hibernación, 17 idiomas y la ISO con instalador."""
    en = """# News

What has changed in NaranjOS, newest first. Anyone who already has NaranjOS gets everything with `zumo actualiza`; the ISO image is rebuilt only for new versions.

## 30 December 2026

- **Clearer install page.** Following a test by a first-time user in VirtualBox: the Install page now explains, step by step, how to enrol the Secure Boot key (the blue "Security Violation" screen), how to check the download on Windows and which settings to use in VirtualBox. The home page figures (493 packages, 7 themes) now agree everywhere.
- **The lock screen clock no longer stops.** It sometimes froze on one minute, mostly in virtual machines: `hyprlock` missed the notice that the new time was ready. It now carries our own patch. Updates also apply automatic lock changes right away, without logging out. You get it with `zumo actualiza`.
- **Automatic lock works again with the screen saver.** When it started, its own window counted as activity and reset the countdown, so the session could stay unlocked on its own. That false wake-up is now ignored and the lock kicks in after 5 minutes with or without a screen saver. The terminal screen saver's sign now has both Ns. You get it with `zumo actualiza`.
- **More reliable lock screen in virtual machines.** In VirtualBox the lock screen froze after a few minutes with the screen off: in a virtual machine the screen now never switches off by itself, and the screen saver is the terminal one (the video one froze the machine). On a real PC the screen does not fully switch off when idle either: the brightness drops and comes back when you press a key or move the mouse, because on a laptop switching it off could leave the desktop without a picture until you logged out. Also, if the lock screen ever crashed, Hyprland now lets another one take over, and any key or the mouse wakes a screen that was switched off. You get it with `zumo actualiza`.
- **The login screen now follows the system language.** Another boot setting kept it in English; the launcher now always reads `/etc/locale.conf`. And the encrypted-disk notice is shown on two lines (Spanish and English) so it no longer gets cut off. You get them with `zumo actualiza`.
- **Login in your language (for real this time), live-session manual and encrypted disk.** The login screen follows the language in `/etc/locale.conf` through a small launcher of our own. The live-session manual (Super + H) opens on top of the welcome window instead of hidden behind it. And the encrypted-disk notice now says in Spanish and English that you have to type the passphrase (nothing is shown as you type). You get them with `zumo actualiza`.
- **The login screen, in your language.** It showed in English even with the system in Spanish: `greetd` now reads the language from `/etc/locale.conf`, so the greeting, username and password prompts use the system language. You get it with `zumo actualiza` and it shows after a reboot.
- **Screen lock in virtual machines (complete fix).** In VirtualBox and VMware the virtual graphics card cannot drive the lock screen: it locked but did not let you type the password. NaranjOS now draws it in software on those machines (on a real PC nothing changes, it keeps using the graphics card). The lock-screen logo is no longer cut off on 800-pixel-high screens. You get it with `zumo actualiza`.
- **The lock screen in VirtualBox.** In a VirtualBox virtual machine the lock screen crashed and the session stayed open without any warning. It now takes its screenshot on the CPU, which works there, and if it still cannot lock it warns you with a red notification instead of failing silently. You get it with `zumo actualiza`.
- **Wallpaper in VirtualBox and installer details.** In VirtualBox the wallpaper cannot be painted (neither `hyprpaper` nor `mpvpaper` can cope with the virtual screen): you now get the theme's plain colour and no red crash notice. On the PC where NaranjOS is developed the wallpaper works. The installer no longer leaves leftovers on the progress line and keeps the screen on from the moment it opens, not only while copying. You get it with `zumo actualiza`.
- **New ISO with these fixes.** The image has been rebuilt and includes everything in this entry. Its size and SHA256 sum are on the home page. If you downloaded the previous one, download again and check the sum.
- **Fixes after a first-time user's test.** The manual (Super + H) opens again, also on computers that exclude documentation. The welcome window of the live session shows up again. On small screens, such as a virtual machine's, the scale adjusts itself so everything fits. The installer no longer turns the screen off while it copies, shows the percentage and the time left, tells you the password minimum before you type it, and Esc cancels in the language menu. Three icons were missing from the Super + Space menu. If you already have NaranjOS you get this with `zumo actualiza`.

## 24 December 2026

- **New ISO image.** The NaranjOS 0.1 ISO has been rebuilt with everything published up to today, Savia 0.1.6 included. Its size and SHA256 sum are on the home page, next to the download. If you already have NaranjOS there is no need to install it again: `zumo actualiza`.
- **Savia 0.1.6: reminders, quick commands and memory.** "Alert me in 20 minutes" and the alert appears even if Savia is closed. Commands carried out at once, without the model: volume, mute, music, brightness, lock, the time and opening the applications on your list (shutting down or restarting ask for a "sí"). And "remember that I live in Seville", "what do you remember about me?", "forget the Seville thing": it only saves what you ask it to, never passwords, and everything stays on your computer. It also closes cleanly with Ctrl+C. If you already have NaranjOS: `zumo actualiza`. It is in section 15.3 of the manual.
- **The menu windows and the camera** are placed correctly on any screen (Hyprland 0.57 does not accept percentages and the rules used percentages).

## 22 December 2026

- **The assistant is called Savia and now has a leaf:** a leaf of glowing veins is drawn at the top of its window (Super + A). It breathes while it waits, lights up with your voice while it listens, sends a pulse from vein to vein while it thinks and beats with the rhythm of its voice when it speaks. If you do not want it: `naranjos-asistente --sin-logo`. In hands-free mode it wakes up with "Oye", "Despierta", "Hey" or "Wake up" followed by "Savia" or "naranjos", in Spanish and in English. The Super + A window is now opaque and a bit larger, and has a new icon. If you already have NaranjOS: `zumo actualiza`. It is in section 15.3 of the manual.

## 20 December 2026

- **A voice assistant that runs on your computer (Super + A):** you type or speak and it answers, with no cloud and no accounts. It uses llama.cpp (Gemma 4 E4B), Whisper and Piper; it knows the time, the weather and how to open websites. No model is in the image: the first time it asks before downloading them (about 5.6 GB in total). If you already have NaranjOS: `zumo instala naranjos-asistente`. It is in section 15.3 of the manual.
- **Windows open where you are:** `naranjos-ventanas`, which remembered where each window was, is now optional (`naranjos-ventanas activa`) and never pins dialogs or system windows.
- **The security chip (TPM) is within reach of your session:** programs that need it can use it without being administrator.
- **Keys from secure servers:** `gpg --recv-keys` works over `hkps`, because `dirmngr` uses the system certificates.

## 14 December 2026

- **The logo takes your theme's colour:** the fruit in the logo on the bar and the lock screen turns lime, lemon, grapefruit, blood orange or breeze with the theme. The boot logo, the ISO and the icons stay orange, because that is the NaranjOS brand. Themes you create use the orange one.
- **All 16 wallpapers change colour with the theme:** the nine new ones (08 to 16) are now recoloured like the rest.
- **New website:** the home page shows NaranjOS inside with an orange slice that comes apart as you scroll, lets you try `zumo` in a simulated terminal with the real catalogue and prepares the download with its SHA256 sum. The other pages have a contents list that follows your reading, a search box for the questions, a timeline in this news page and a colour-coded status.
- **Boot time measured:** 11.2 s from pressing the button to the login screen on the author's laptop (4.1 s of it is the computer's firmware).

## 11 December 2026

- **Animated screensaver:** after 2.5 minutes of inactivity a looping NaranjOS video fills the screen: *Orchard with fireflies*, *Sea and sailboat* or *Orange silk* (or the usual sign in the terminal). Any key or the mouse dismisses it. `naranjos-salvapantallas elige` shows them with a preview, `naranjos-salvapantallas tiempo 3` changes when it starts, and you can add your own videos in `~/.local/share/naranjos/salvapantallas/`.
- **New wallpapers (16 in total):** Silk, Sunset in the orchard, Sailboat at sunset, Glass, Mountains, Dunes, City at night, Cosmos and Azahar (light), in every colour theme.
- **Choose a wallpaper:** `naranjos fondo` (or Super + Ctrl + Shift + Space) opens a gallery with previews; when you change theme, the wallpaper you chose stays. Your own images go in `~/.local/share/naranjos/fondos`.
- **The moving desktop wallpaper is gone:** animation now lives in the screensaver. Anyone who had it on goes back to the image by themselves (`naranjos-fondo-video apaga`).

## 9 December 2026

- **VirtualBox 7.2:** `zumo instala virtualbox`. It brings its own interface (Qt 6.8), the kernel modules already built and signed with your computer's key (it works with Secure Boot) and the `vboxusers` group (`sudo usermod -aG vboxusers $USER` and log back in). Tested with a Debian virtual machine. No *Extension Pack*, *Guest Additions* or screen recording; if KVM is in use you have to unload it (`sudo modprobe -r kvm_intel`). Manual, section 20.3.
- **Bluetooth headphones:** a guide in section 12 of the manual (tested with a pair of headphones), and a note on projectors and second monitors in 7.4.

## 8 December 2026

- **Tested on a real computer:** hibernating, reaching the rescue console and a video call with screen sharing (the manual and the *Status* page now say so).
- **Documentation for everyday use:** a “What works and what does not” table at the start of the manual, “After installing: update” (2.8), “If you come from Windows or macOS” (3.1) and “Working every day: documents, video calls and screen sharing” (15.2); on the website, a guide for those who want it as their main system (*Status* page) and new questions.
- **Printing (new; tested with a Brother HL-1110):** `zumo install naranjos-impresion` brings CUPS, the print filters, Ghostscript and `ipp-usb`, plus the `naranjos-impresoras` helper (`añade-usb`, `añade-red`, `prueba`…). No accounts and no network discovery (there is no mDNS): modern printers need no driver (IPP) and the `brlaser` driver is included for many Brother lasers (HL-1110…). GTK programs now show your printers in “Print”. Scanners: not yet.

## 7 December 2026

- **Privacy, security and contributing:** a new [Privacy](privacidad.html) page (everything NaranjOS does with the Internet and how to avoid it), `SECURITY.md` (how to report a security problem), `CONTRIBUTING.md` (how to help, with an example recipe) and a new `README.md` pointing to everything. The manual gains section 11.6 and links to the website.
- **A more complete manual:** new sections on uninstalling NaranjOS, accessibility, which program to use for what, resetting the computer, laptops (touchpad, brightness, battery), date and time, a forgotten password and rescue mode. This website gains the frequently-asked-questions and news pages.
- **A 25-chapter manual** (Spanish and English, with a PDF): disks and USB sticks, backups, games and NVIDIA, and accounts and passwords.
- **New programs:** `ntfs-3g` (tools for Windows disks), `rsync` (copying folders) and `restic` (encrypted backups).
- **The full manual on the web** and as a PDF, with the installation guide up to date.
- **`naranjos-instala-app`:** installs programs from the repository, Flathub, a `.deb`, an `.AppImage` or a `.flatpakref`, with a double-click. `zumo` moves to version 0.4.0.
- **The new ISO** includes `xdg-utils` (programs open links and files) and a wallpaper that also shows in virtual machines without 3D, without the red warning of before.
- **Boot permissions** and the theme inside Flatpak apps (`naranjos-tema flatpak`).

## 5 December 2026

- **The ISO image was replaced** with one with a stricter privacy check: it carries no data from the computer that made it.

## 4 December 2026

- **NaranjOS 0.1 "Semilla":** the first public version. A Hyprland desktop with seven citrus themes, `zumo`, system snapshots, security with `peel`, hibernation, 17 languages and the ISO with an installer."""
    pagina("novedades.html", "Novedades", "News", es_en(es, en))


# ---------------------------------------------------------------- privacidad
def pagina_privacidad():
    es, en = (R / "PRIVACIDAD.md").read_text(encoding="utf-8").split("<!--EN-->")
    pagina("privacidad.html", "Privacidad", "Privacy", es_en(es.strip(), en.strip()))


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


# ---------------------------------------------------------------- catálogo para la terminal de la portada (7z26)
def catalogo_web():
    import json, re
    out = []
    for pk in sorted(R.glob("*/PKGBUILD")):
        s = pk.read_text(encoding="utf-8", errors="ignore")
        n = re.search(r"^pkgname=['\"]?([^'\"\n]+)", s, re.M); v = re.search(r"^pkgver=([^\n]+)", s, re.M)
        d = re.search(r"^pkgdesc=(['\"])(.*?)\1", s, re.M)
        if n and v and d and "$" not in n.group(1):
            out.append([n.group(1), v.group(1).strip("'\""), d.group(2)])
    (D / "catalogo.json").write_text(json.dumps(out, ensure_ascii=False) + "\n", encoding="utf-8")


catalogo_web()

pagina_instalar()
pagina_estado()
pagina_manual()
pagina_preguntas()
pagina_novedades()
pagina_privacidad()
pagina_licencias()
print("web: docs/ al día")
