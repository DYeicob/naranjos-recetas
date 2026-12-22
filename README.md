<p align="center"><img src="docs/img/logo-64.png" alt="" width="64" height="64"></p>

# NaranjOS

**Español** · [English](#english)

NaranjOS es un sistema operativo Linux **hecho desde cero** (a partir de Linux From Scratch 13.1, con systemd), con un escritorio moderno en Hyprland, oscuro y con acentos naranja. Es libre y gratis, sin cuentas, sin publicidad y sin telemetría. Este repositorio tiene las **recetas** (`PKGBUILD`) de todos sus paquetes, las herramientas para construirlos y el manual y la web.

> **Estado: primera versión (0.1 «Semilla»), sin garantía.** Se usa a diario en el portátil de su autor, pero la imagen de instalación todavía **no se ha probado en un PC real desde un USB**, solo en máquinas virtuales. Lo que está probado y lo que no, está en [Estado](https://dyeicob.github.io/naranjos-recetas/estado.html).

## Dónde está cada cosa

| Quiero… | Ir a |
|---|---|
| Instalar NaranjOS | [Instalar](https://dyeicob.github.io/naranjos-recetas/instalar.html) |
| Aprender a usarlo | [Manual](https://dyeicob.github.io/naranjos-recetas/manual.html) · PDF en [español](https://dyeicob.github.io/naranjos-recetas/naranjos-manual.pdf) y en [inglés](https://dyeicob.github.io/naranjos-recetas/naranjos-manual-en.pdf) |
| Resolver una duda | [Preguntas frecuentes y ayuda](https://dyeicob.github.io/naranjos-recetas/preguntas.html) |
| Saber qué ha cambiado | [Novedades](https://dyeicob.github.io/naranjos-recetas/novedades.html) |
| Saber qué funciona y qué falta | [Estado](https://dyeicob.github.io/naranjos-recetas/estado.html) |
| Saber qué sale de mi equipo | [Privacidad](https://dyeicob.github.io/naranjos-recetas/privacidad.html) ([`PRIVACIDAD.md`](PRIVACIDAD.md)) |
| Avisar de un fallo de seguridad | [`SECURITY.md`](SECURITY.md) |
| Ayudar (probar, traducir, recetas…) | [`CONTRIBUTING.md`](CONTRIBUTING.md) |
| Ver las licencias | [`LICENCIAS.md`](LICENCIAS.md) y [`AVISO-LEGAL.md`](AVISO-LEGAL.md) |

La web es https://dyeicob.github.io/naranjos-recetas/ (la portada).

## Qué lleva

Escritorio Hyprland con siete temas cítricos, `zumo` (el gestor de paquetes), instantáneas del sistema (Btrfs), disco cifrado (LUKS2), seguridad con `peel` (cortafuegos, antivirus, protección USB, DNS cifrado, AppArmor), hibernación, 17 idiomas, Savia, un asistente de voz local (sin nube; los modelos se descargan al usarlo) y un instalador propio. Los detalles, en el [manual](https://dyeicob.github.io/naranjos-recetas/manual.html).

## Los paquetes: zumo y las recetas

Los paquetes se instalan con **zumo**, que por dentro usa el motor de pacman: `zumo instala <nombre>` busca en el repositorio de NaranjOS y en Flathub, y también instala un `.deb`, un `.AppImage` o un `.flatpakref`. Cada carpeta de este repositorio es una receta; algunas de las primeras:

| Receta | Qué es |
|---|---|
| `naranjos-base` | Registra en zumo el sistema base construido con LFS/BLFS 13.1 |
| `pacman` | Motor de paquetes (pacman 7.1.0) con la configuración de NaranjOS |
| `zumo` | El comando `zumo`: `instala`, `quita`, `actualiza`, `busca`… |

### Paquetes firmados

Los paquetes compilados y la base de datos del repositorio están en la [Release `naranjos-core`](https://github.com/DYeicob/naranjos-recetas/releases/tag/naranjos-core). El código fuente original que se usó está en la Release `naranjos-fuentes`. Todos los paquetes van firmados con la clave de NaranjOS:

```
NaranjOS Packager (Yeicob)
24D20F18D4A51E6B5222A5A2FCCC1B88ED9963AD
```

La clave pública está en [`claves/naranjos-packager.asc`](claves/naranjos-packager.asc) y en los keyservers `keyserver.ubuntu.com` y `keys.openpgp.org`. Para usar el repositorio desde cualquier NaranjOS, `/etc/pacman.conf` incluye:

```
[naranjos-core]
Server = https://github.com/DYeicob/naranjos-recetas/releases/download/naranjos-core
```

### Construir una receta

En NaranjOS: `zumo exprime <receta>` (compila, firma y añade a tu repositorio local). Para compilar sin firmar, `cd <receta> && makepkg -f`. Cómo escribir una receta nueva: [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Licencia

Las recetas y las herramientas se publican bajo GPL-3.0-or-later (ver [`LICENSE`](LICENSE)). Cada paquete conserva la licencia de su proyecto original: la lista completa, lo que no es libre y dónde está el código fuente de cada paquete, en [`LICENCIAS.md`](LICENCIAS.md). El arte de NaranjOS (logo y fondos) se publica con CC BY-SA 4.0.

## Flujo de trabajo del mantenedor

1. Las recetas se escriben y se suben a este repositorio.
2. En NaranjOS: `git pull` y `zumo exprime <receta>` (o una tanda entera con `bash herramientas/tanda.sh <nombre>`).
3. Los paquetes firmados y sus fuentes se publican en las Releases `naranjos-core` y `naranjos-fuentes`.

---

## English

NaranjOS is a Linux operating system **built from scratch** (from Linux From Scratch 13.1, with systemd), with a modern Hyprland desktop, dark with orange accents. It is free, with no accounts, no ads and no telemetry, and it ships a local voice assistant (no cloud; its models are downloaded when you use it). This repository holds the **recipes** (`PKGBUILD`) of all its packages, the tools to build them, and the manual and website.

> **Status: first release (0.1 "Semilla"), no warranty.** It is used daily on its author's laptop, but the install image has **not yet been tested on a real PC from a USB stick**, only in virtual machines. What is tested and what is not is on the [Status](https://dyeicob.github.io/naranjos-recetas/estado.html) page.

| I want to… | Go to |
|---|---|
| Install NaranjOS | [Install](https://dyeicob.github.io/naranjos-recetas/instalar.html) |
| Learn to use it | [Manual](https://dyeicob.github.io/naranjos-recetas/manual-en.html) · PDF in [English](https://dyeicob.github.io/naranjos-recetas/naranjos-manual-en.pdf) and [Spanish](https://dyeicob.github.io/naranjos-recetas/naranjos-manual.pdf) |
| Solve a problem | [FAQ and help](https://dyeicob.github.io/naranjos-recetas/preguntas.html) |
| See what changed | [News](https://dyeicob.github.io/naranjos-recetas/novedades.html) |
| See what works and what is missing | [Status](https://dyeicob.github.io/naranjos-recetas/estado.html) |
| Know what leaves my computer | [Privacy](https://dyeicob.github.io/naranjos-recetas/privacidad.html) ([`PRIVACIDAD.md`](PRIVACIDAD.md)) |
| Report a security problem | [`SECURITY.md`](SECURITY.md) |
| Help (test, translate, recipes…) | [`CONTRIBUTING.md`](CONTRIBUTING.md) |
| See the licences | [`LICENCIAS.md`](LICENCIAS.md) and [`AVISO-LEGAL.md`](AVISO-LEGAL.md) |

Packages are installed with **zumo** (pacman's engine inside): `zumo instala <name>` searches the NaranjOS repository and Flathub. Signed packages are in the [`naranjos-core` Release](https://github.com/DYeicob/naranjos-recetas/releases/tag/naranjos-core), signed with key `24D20F18D4A51E6B5222A5A2FCCC1B88ED9963AD` (public key in [`claves/naranjos-packager.asc`](claves/naranjos-packager.asc)); their source code is in the `naranjos-fuentes` Release. Recipes and tools are GPL-3.0-or-later; each package keeps its original licence; the artwork is CC BY-SA 4.0.
