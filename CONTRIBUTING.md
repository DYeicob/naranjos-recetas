# Colaborar · Contributing

## Español

NaranjOS es software libre y toda ayuda es bienvenida, también si no sabes programar. No hace falta pedir permiso: abre una *issue* o un *pull request* en https://github.com/DYeicob/naranjos-recetas

Antes de nada: el proyecto decide que **nada que pida una cuenta o dinero** entra en NaranjOS, y que **nada personal** (ficheros, claves, contraseñas, historiales) puede acabar en la ISO ni en los paquetes.

### Formas de ayudar (de menos a más técnica)

1. **Probar y contar.** Lo que más falta es la ISO instalada en un **PC real desde un USB**: dinos qué modelo era y qué funcionó. También ayuda mucho probar dos monitores, Steam y los juegos, la NVIDIA, `restic`/`rsync`/`ntfs-3g` y los pasos del manual marcados «Sin probar» (modo de rescate, desinstalar).
2. **Contar errores y lo que echas en falta**, con el modelo del equipo y el mensaje de error (apartado 23 del manual). Pedir cosas también es colaborar: hoy faltan impresoras, Wine y accesibilidad.
3. **Traducir.** NaranjOS está en 17 idiomas, pero salvo el gallego ningún hablante nativo los ha revisado. La guía está en [`naranjos-idiomas/traducir.md`](naranjos-idiomas/traducir.md): se trabaja con ficheros `.po`, sin programar. También sirve **revisar** una traducción que ya existe.
4. **Mejorar el manual y la web.** El manual está en [`naranjos-escritorio/manual.md`](naranjos-escritorio/manual.md) (español) y `manual-en.md` (inglés); las preguntas frecuentes, las novedades y el resto de la web las genera `herramientas/construye-web.py`. Si ves un error, una frase confusa o algo que falta, un *pull request* con el cambio es lo mejor.
5. **Escribir o actualizar una receta** de un programa libre.

### Una receta

Cada paquete es una carpeta con un `PKGBUILD` (el formato de Arch Linux, que usa el motor de pacman de zumo). Lo mínimo:

```bash
pkgname=rsync
pkgver=3.5.2
pkgrel=1
pkgdesc='Copia de ficheros y carpetas, en local o por SSH'
arch=('x86_64')
url='https://rsync.samba.org'
license=('GPL-3.0-or-later')
depends=()
makedepends=()
source=('https://download.samba.org/pub/rsync/src/rsync-3.5.2.tar.gz')
sha256sums=('…')          # la suma del fichero original
build()   { cd "rsync-$pkgver"; ./configure --prefix=/usr; make; }
package() { cd "rsync-$pkgver"; make DESTDIR="$pkgdir" install
            install -Dm644 COPYING "$pkgdir/usr/share/licenses/$pkgname/COPYING"; }
```

Reglas del proyecto:

- **Siempre del código fuente original**, con su `sha256sums` y su licencia en `license=`.
- **Dependencias exactas** (`depends` y `makedepends`): no se da por hecho que algo esté instalado.
- **Instalar en `/usr`** (en NaranjOS `/bin` y `/sbin` son enlaces a `usr/`; si un programa instala en `/bin`, se mueve a `usr/bin` en `package()`).
- **Quitar lo que no hace falta** (`--disable-…`) para que el paquete no dependa de librerías de más.
- **Instalar la licencia** en `/usr/share/licenses/<paquete>/`.
- Si compilas algo en tu equipo, di en el *pull request* con qué versión de NaranjOS y si probaste que el programa **funciona** (no solo que compila).

Para construirla en NaranjOS: `zumo exprime <receta>` (compila, firma y añade a tu repositorio local). Una tanda de recetas se compila en orden con `bash herramientas/tanda.sh <nombre>`, que lee la lista `herramientas/tanda-<nombre>.txt`.

### Qué hace falta saber de las herramientas

- `herramientas/publica-repo.sh`, `fuentes.sh`, `comprueba-repo.sh` y `publica-iso.sh` son para quien mantiene el repositorio y **necesitan la clave de firma**, que **nunca** se sube al repositorio.
- No subas ficheros de más de 50 MB al repositorio: los paquetes y las fuentes van en las Releases.
- Las traducciones no necesitan nada de esto: basta con un editor de texto.

### Cómo enviar tu cambio

1. Haz un *fork*, crea una rama y haz tu cambio.
2. Abre un *pull request* explicando **qué** cambia y **por qué**. Uno pequeño y claro se revisa antes que uno enorme.
3. Todo lo que envíes se publica con la licencia del proyecto (GPL-3.0-or-later para recetas y herramientas; CC BY-SA 4.0 para el arte). Al enviarlo aceptas eso.

Para fallos de seguridad **no** uses una *issue*: mira [`SECURITY.md`](SECURITY.md).

## English

NaranjOS is free software and every kind of help is welcome, including if you do not program. You do not need to ask permission: open an issue or a pull request at https://github.com/DYeicob/naranjos-recetas

First of all: the project's rule is that **nothing that needs an account or money** goes into NaranjOS, and that **nothing personal** (files, keys, passwords, histories) may end up in the ISO or the packages.

### Ways to help (least to most technical)

1. **Test and report.** What is missing most is the ISO installed on a **real PC from a USB stick**: tell us the model and what worked. Testing two monitors, Steam and games, NVIDIA, `restic`/`rsync`/`ntfs-3g` and the manual steps marked "Not tested" (rescue mode, uninstalling) helps a lot too.
2. **Report bugs and what you miss**, with the computer's model and the error message (section 23 of the manual). Asking for things is also contributing: printers, Wine and accessibility are missing today.
3. **Translate.** NaranjOS is in 17 languages, but except for Galician no native speaker has reviewed them. The guide is in [`naranjos-idiomas/traducir.md`](naranjos-idiomas/traducir.md): you work with `.po` files, no programming. **Reviewing** an existing translation helps too.
4. **Improve the manual and the website.** The manual is in [`naranjos-escritorio/manual.md`](naranjos-escritorio/manual.md) (Spanish) and `manual-en.md` (English); the FAQ, the news and the rest of the site are generated by `herramientas/construye-web.py`. If you see a mistake, a confusing sentence or something missing, a pull request with the change is best.
5. **Write or update a recipe** for a free program.

### A recipe

Each package is a folder with a `PKGBUILD` (the Arch Linux format, used by zumo's pacman engine). The minimum:

```bash
pkgname=rsync
pkgver=3.5.2
pkgrel=1
pkgdesc='Copy files and folders, locally or over SSH'
arch=('x86_64')
url='https://rsync.samba.org'
license=('GPL-3.0-or-later')
depends=()
makedepends=()
source=('https://download.samba.org/pub/rsync/src/rsync-3.5.2.tar.gz')
sha256sums=('…')          # the checksum of the original file
build()   { cd "rsync-$pkgver"; ./configure --prefix=/usr; make; }
package() { cd "rsync-$pkgver"; make DESTDIR="$pkgdir" install
            install -Dm644 COPYING "$pkgdir/usr/share/licenses/$pkgname/COPYING"; }
```

Project rules:

- **Always from the original source code**, with its `sha256sums` and its licence in `license=`.
- **Exact dependencies** (`depends` and `makedepends`): nothing is assumed to be installed.
- **Install into `/usr`** (in NaranjOS `/bin` and `/sbin` are links to `usr/`; if a program installs into `/bin`, move it to `usr/bin` in `package()`).
- **Switch off what is not needed** (`--disable-…`) so the package does not depend on extra libraries.
- **Install the licence** in `/usr/share/licenses/<package>/`.
- If you build something on your computer, say in the pull request which NaranjOS version you used and whether you checked that the program **works** (not just that it compiles).

To build it on NaranjOS: `zumo exprime <recipe>` (compiles, signs and adds to your local repository). A batch of recipes is built in order with `bash herramientas/tanda.sh <name>`, which reads the list `herramientas/tanda-<name>.txt`.

### What to know about the tools

- `herramientas/publica-repo.sh`, `fuentes.sh`, `comprueba-repo.sh` and `publica-iso.sh` are for whoever maintains the repository and **need the signing key**, which is **never** uploaded to the repository.
- Do not upload files over 50 MB to the repository: packages and sources go in the Releases.
- Translations need none of this: a text editor is enough.

### How to send your change

1. Make a fork, create a branch and make your change.
2. Open a pull request explaining **what** changes and **why**. A small, clear one gets reviewed sooner than a huge one.
3. Everything you send is published under the project's licence (GPL-3.0-or-later for recipes and tools; CC BY-SA 4.0 for artwork). By sending it you accept that.

For security problems do **not** use an issue: see [`SECURITY.md`](SECURITY.md).
