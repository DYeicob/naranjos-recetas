# Licencias de NaranjOS

_Generado por `naranjos-tanda-7q.sh` el 2026-12-21 a partir de las recetas del repositorio. Se instala en `/usr/share/doc/naranjos/LICENCIAS.md`._

NaranjOS está hecho casi entero de software libre. Cada paquete conserva la licencia de su proyecto original;
lo propio de NaranjOS se publica así:

| Qué | Licencia |
|---|---|
| Recetas (PKGBUILD), `zumo`, `fotos`, `peel`, `naranjos-*` y demás herramientas propias | GPL-3.0-or-later |
| Arte: logo y fondos de pantalla (`naranjos-fondos`) | CC BY-SA 4.0 · © Yeicob (DYeicob) |
| Cursor (`naranjos-cursor`, Bibata Modern recoloreado) | GPL-3.0-or-later |

## Código fuente

Para cumplir la GPL y las demás licencias, el código fuente **exacto** de cada paquete (la receta, los parches y la
fuente original, tal y como se compiló) está en la Release
[`naranjos-fuentes`](https://github.com/DYeicob/naranjos-recetas/releases/tag/naranjos-fuentes): un fichero
`<receta>-<versión>.src.tar.gz` por paquete. Desde NaranjOS: `zumo fuentes <paquete>`.

Los textos completos de las licencias están en `/usr/share/licenses/<paquete>/` (y los genéricos en
`/usr/share/licenses/common/`). Desde NaranjOS: `zumo licencia <paquete>`.

## Lo que no es software libre (pero se puede redistribuir)

| Paquete | Qué es | Licencia |
|---|---|---|
| `linux-firmware` | Firmware de WiFi, gráficas, Bluetooth… que necesita el hardware | Licencias de cada fabricante que permiten redistribuirlo (`WHENCE`) |
| `sof-firmware` | Firmware de sonido de Intel (SOF) | BSD-3-Clause + licencia de Intel |
| `intel-ucode` | Microcódigo de los procesadores Intel | Licencia de Intel (redistribuible sin modificar) |
| `naranjos-shim` | `shimx64.efi` firmado por Microsoft para arrancar con Secure Boot | BSD-2-Clause; binario de Ubuntu (`shim-signed` 1.59+15.8-0ubuntu2), su fuente es el paquete `shim` de Ubuntu |
| `nvidia-utils` | Parte de usuario del controlador de NVIDIA (OpenGL, Vulkan, CUDA), que NVIDIA publica sin código fuente | Licencia de NVIDIA (`LicenseRef-NVIDIA`), redistribuible |

Las aplicaciones de Flathub (por ejemplo Firefox) llegan con Flatpak y tienen su propia licencia; no forman parte
del repositorio `naranjos-core`.

## El asistente de voz: lo que lleva dentro

`naranjos-asistente` (GPL-3.0-or-later) trae su propio entorno de Python en `/usr/lib/naranjos-asistente/site-packages`, con **39 paquetes de Python** (ruedas oficiales de PyPI, fijadas por su sha256). Sus licencias son MIT, BSD, Apache-2.0, MPL-2.0, PSF-2.0 y GPL-3.0 o posterior; la lista, paquete a paquete, está en `/usr/share/licenses/naranjos-asistente/NOTICE`. Las ruedas originales, sin cambios, van dentro del `naranjos-asistente-<versión>.src.tar.gz` de la Release `naranjos-fuentes`. Sus compañeros `llama.cpp` (MIT) y `portaudio` (MIT) son paquetes aparte, con su fuente en la misma Release. Ningún modelo va en la imagen (licencias de los modelos: [AVISO-LEGAL.md](AVISO-LEGAL.md)).

**FFmpeg, x264, x265 y GnuTLS dentro de `av`.** La rueda de `av` (PyAV) trae, en su carpeta `av.libs`, **FFmpeg con x264 y x265 (GPL)** y **GnuTLS (LGPL)**, compilados por el proyecto PyAV. Su código fuente está en:

- La Release [`naranjos-fuentes`](https://github.com/DYeicob/naranjos-recetas/releases/tag/naranjos-fuentes): `av-sdist-<versión>.src.tar.gz` es el código fuente de `av` (PyAV) tal como está en PyPI. FFmpeg, x264, x265 y GnuTLS no van ahí: PyAV los compila aparte para sus ruedas.
- La misma Release: `ffmpeg-9.0.2.src.tar.gz`, `x264-b35605ace.src.tar.gz`, `x265-4.3.src.tar.gz` y `gnutls-3.8.13.src.tar.gz`, las versiones que PyAV declara para sus ruedas. En la rueda instalada x265 se identifica como 4.3+1 y `libavutil` como 61.19; si ves alguna diferencia con lo publicado, pide el código exacto (último punto).
- Los proyectos originales: FFmpeg (`ffmpeg.org`), x264 (`videolan.org/developers/x264.html`), x265 (`x265.org`) y GnuTLS (`gnutls.org`), y el repositorio `PyAV-Org/pyav-ffmpeg`, donde PyAV compila esas bibliotecas para sus ruedas.
- Si necesitas el código fuente exacto y no lo encuentras, pídelo abriendo una *issue* en GitHub: se te dará sin coste durante al menos tres años (GPL-3.0, apartado 6b).

## Todos los paquetes

| Paquete | Versión | Licencia (SPDX) |
|---|---|---|
| `aardvark-dns` | 2.1.0-1 | Apache-2.0 |
| `abseil-cpp` | 20260817.0-1 | Apache-2.0 |
| `acl` | 2.4.0-1 | LGPL-2.1-or-later · GPL-2.0-or-later |
| `acpica` | 20250404-1 | GPL-2.0-only · BSD-3-Clause |
| `adwaita-icon-theme` | 50.0-1 | LGPL-3.0-or-later OR CC-BY-SA-3.0 |
| `aircrack-ng` | 1.7-1 | GPL-2.0-or-later |
| `alsa-lib` | 1.2.16.1-1 | LGPL-2.1-or-later |
| `alsa-utils` | 1.2.16-1 | GPL-2.0-or-later |
| `anthy-unicode` | 1.0.0.20260213-1 | LGPL-2.1-or-later · GPL-2.0-or-later |
| `apparmor` | 4.1.8-1 | GPL-2.0-only · LGPL-2.1-only |
| `appstream` | 1.2.3-1 | LGPL-2.1-or-later |
| `aquamarine` | 0.16.0-1 | BSD-3-Clause |
| `at-spi2-core` | 2.60.6-1 | LGPL-2.1-or-later |
| `atkmm` | 2.28.5-1 | LGPL-2.1-or-later |
| `attr` | 2.6.0-1 | LGPL-2.1-or-later · GPL-2.0-or-later |
| `autoconf` | 2.73-1 | GPL-3.0-or-later |
| `automake` | 1.18.1-1 | GPL-2.0-or-later |
| `bash` | 5.3-1 | GPL-3.0-or-later |
| `bat` | 0.26.1-1 | MIT OR Apache-2.0 |
| `bc` | 7.0.3-1 | BSD-2-Clause |
| `binutils` | 2.47-1 | GPL-3.0-or-later |
| `bison` | 3.8.2-1 | GPL-3.0-or-later |
| `bluetui` | 0.8.2-1 | GPL-3.0-only |
| `bluez` | 5.87-1 | GPL-2.0-only AND LGPL-2.1-or-later |
| `boost` | 1.92.0-1 | BSL-1.0 |
| `brightnessctl` | 0.5.1-1 | MIT |
| `brlaser` | 6-1 | GPL-2.0-or-later |
| `brotli` | 1.2.0-1 | MIT |
| `btop` | 1.4.8-1 | Apache-2.0 |
| `btrfs-progs` | 6.19.1-1 | GPL-2.0-only · LGPL-2.1-only |
| `bubblewrap` | 0.12.0-1 | LGPL-2.0-or-later |
| `bzip2` | 1.0.8-1 | bzip2-1.0.6 |
| `cairo` | 1.18.4-1 | LGPL-2.1-only OR MPL-1.1 |
| `cairomm` | 1.14.6-1 | LGPL-2.0-or-later |
| `cargo-c` | 0.10.24-1 | MIT |
| `clamav` | 1.5.5-1 | GPL-2.0-only |
| `cmake` | 4.4.2-1 | BSD-3-Clause |
| `conmon` | 2.2.1-1 | Apache-2.0 |
| `coreutils` | 9.11-1 | GPL-3.0-or-later |
| `corrosion` | 0.6.1-1 | MIT |
| `crun` | 1.31-1 | GPL-2.0-or-later · LGPL-2.1-or-later |
| `cryptsetup` | 2.8.7-1 | GPL-2.0-or-later · LGPL-2.1-or-later |
| `cups` | 2.4.20-1 | Apache-2.0 |
| `cups-filters` | 2.0.1-1 | Apache-2.0 |
| `curl` | 8.23.0-1 | curl |
| `dbus` | 1.16.2-1 | AFL-2.1 · GPL-2.0-or-later |
| `dconf` | 0.49.0-1 | LGPL-2.1-or-later |
| `ddcutil` | 3.0.2-1 | GPL-2.0-or-later |
| `dejagnu` | 1.6.3-1 | GPL-3.0-or-later |
| `desktop-file-utils` | 0.29-1 | GPL-2.0-or-later |
| `diffutils` | 3.12-1 | GPL-3.0-or-later |
| `dosfstools` | 4.2-1 | GPL-3.0-or-later |
| `dua-cli` | 3.0.3-1 | MIT |
| `duktape` | 2.7.0-1 | MIT |
| `e2fsprogs` | 1.47.4-1 | GPL-2.0-or-later · LGPL-2.0-or-later · MIT |
| `efibootmgr` | 18-1 | GPL-2.0-or-later |
| `efivar` | 39-1 | LGPL-2.1-or-later |
| `elfutils` | 0.195-1 | GPL-2.0-or-later · LGPL-3.0-or-later |
| `exfatprogs` | 1.3.0-1 | GPL-2.0-or-later |
| `exo` | 4.20.0-1 | GPL-2.0-or-later · LGPL-2.0-or-later |
| `expat` | 2.8.3-1 | MIT |
| `expect` | 5.45.4-1 | LicenseRef-expect |
| `extra-cmake-modules` | 6.32.0-1 | BSD-3-Clause |
| `eza` | 0.23.5-1 | EUPL-1.2 |
| `fakeroot` | 2.1.4-1 | GPL-3.0-or-later |
| `fcft` | 3.3.3-1 | MIT |
| `fcitx5` | 5.1.23-1 | LGPL-2.1-or-later |
| `fcitx5-anthy` | 5.1.11-1 | GPL-2.0-or-later |
| `fcitx5-chewing` | 5.1.13-1 | LGPL-2.1-or-later |
| `fcitx5-chinese-addons` | 5.1.15-1 | LGPL-2.1-or-later · GPL-2.0-or-later |
| `fcitx5-gtk` | 5.1.7-1 | LGPL-2.1-or-later |
| `fcitx5-hangul` | 5.1.11-1 | LGPL-2.1-or-later |
| `fcitx5-table-extra` | 5.1.12-1 | GPL-2.0-or-later |
| `fd` | 10.5.2-1 | MIT OR Apache-2.0 |
| `ffmpeg` | 9.0.1-1 | GPL-3.0-or-later |
| `ffuf` | 2.3.0-1 | MIT |
| `file` | 5.48-1 | BSD-2-Clause |
| `findutils` | 4.11.0-1 | GPL-3.0-or-later |
| `flatpak` | 1.18.4-1 | LGPL-2.1-or-later |
| `flex` | 2.6.4-1 | BSD-2-Clause |
| `fmt` | 12.2.0-1 | MIT |
| `fontconfig` | 2.18.3-1 | HPND AND Unicode-DFS-2016 |
| `foot` | 1.28.0-4 | MIT |
| `fprintd` | 1.94.5-1 | GPL-2.0-or-later |
| `freetype2` | 2.14.3-1 | FTL OR GPL-2.0-or-later |
| `fribidi` | 1.0.16-1 | LGPL-2.1-or-later |
| `fuse3` | 3.18.2-1 | GPL-2.0-only AND LGPL-2.1-only |
| `fuzzel` | 1.15.0-1 | MIT |
| `fzf` | 0.75.0-1 | MIT |
| `gawk` | 5.4.1-2 | GPL-3.0-or-later |
| `gcc` | 16.2.0-2 | GPL-3.0-or-later · GCC-exception-3.1 |
| `gdbm` | 1.26-1 | GPL-3.0-or-later |
| `gdk-pixbuf2` | 2.44.7-1 | LGPL-2.1-or-later |
| `gettext` | 1.0-1 | GPL-3.0-or-later · LGPL-2.1-or-later |
| `ghostscript` | 10.08.0-1 | AGPL-3.0-or-later |
| `giflib` | 6.1.3-1 | MIT |
| `git` | 2.55.0-1 | GPL-2.0-only |
| `github-cli` | 2.106.1-1 | MIT |
| `glaze` | 9.1.0-1 | MIT |
| `glib2` | 2.88.3-1 | LGPL-2.1-or-later |
| `glibc` | 2.44-1 | LGPL-2.1-or-later · GPL-2.0-or-later |
| `glibmm` | 2.66.10-1 | LGPL-2.1-or-later |
| `glslang` | 16.5.0-1 | BSD-2-Clause AND BSD-3-Clause AND GPL-3.0-or-later AND Apache-2.0 AND MIT |
| `gmp` | 6.3.0-1 | LGPL-3.0-or-later · GPL-2.0-or-later |
| `gnu-efi` | 4.0.4-1 | GPL-2.0-or-later · BSD-2-Clause · BSD-3-Clause |
| `gnupg` | 2.5.21-3 | GPL-3.0-or-later |
| `go` | 1.27.4-1 | BSD-3-Clause |
| `gobject-introspection` | 1.86.0-1 | LGPL-2.0-or-later · GPL-2.0-or-later |
| `gobuster` | 3.8.2-1 | Apache-2.0 |
| `gperf` | 3.3-1 | GPL-3.0-or-later |
| `gpgme` | 2.1.2-1 | LGPL-2.1-or-later |
| `greetd` | 0.10.3-2 | GPL-3.0-only |
| `grep` | 3.12-1 | GPL-3.0-or-later |
| `grim` | 1.5.0-1 | MIT |
| `groff` | 1.24.1-1 | GPL-3.0-or-later |
| `grub` | 2.14-1 | GPL-3.0-or-later |
| `gsettings-desktop-schemas` | 50.1-1 | LGPL-2.1-or-later |
| `gst-plugins-base` | 1.28.6-1 | LGPL-2.1-or-later |
| `gstreamer` | 1.28.6-1 | LGPL-2.1-or-later |
| `gtk-layer-shell` | 0.10.1-1 | LGPL-3.0-or-later AND GPL-3.0-or-later AND MIT |
| `gtk3` | 3.24.52-2 | LGPL-2.1-or-later |
| `gtkmm3` | 3.24.11-1 | LGPL-2.1-or-later |
| `gvfs` | 1.60.2-1 | LGPL-2.0-or-later |
| `gzip` | 1.14-1 | GPL-3.0-or-later |
| `harfbuzz` | 14.3.1-1 | MIT |
| `hicolor-icon-theme` | 0.18-1 | GPL-2.0-only |
| `highway` | 1.4.0-1 | Apache-2.0 OR BSD-3-Clause |
| `hwdata` | 0.410-1 | GPL-2.0-or-later |
| `hydra` | 9.7-1 | AGPL-3.0-only |
| `hyprbars` | 0.57.0-1 | BSD-3-Clause |
| `hyprcursor` | 0.1.13-1 | BSD-3-Clause |
| `hyprgraphics` | 0.6.0-1 | BSD-3-Clause |
| `hypridle` | 0.1.8-1 | BSD-3-Clause |
| `hyprland` | 0.57.2-2 | BSD-3-Clause |
| `hyprland-guiutils` | 0.2.2-2 | BSD-3-Clause |
| `hyprland-protocols` | 0.8.0-1 | BSD-3-Clause |
| `hyprlang` | 0.6.8-1 | LGPL-3.0-only |
| `hyprlock` | 0.9.7-1 | BSD-3-Clause |
| `hyprpaper` | 0.8.5-1 | BSD-3-Clause |
| `hyprsunset` | 0.4.0-1 | BSD-3-Clause |
| `hyprtoolkit` | 0.6.0-1 | BSD-3-Clause |
| `hyprutils` | 0.14.3-1 | BSD-3-Clause |
| `hyprwayland-scanner` | 0.4.6-1 | BSD-3-Clause |
| `hyprwire` | 0.3.1-1 | BSD-3-Clause |
| `iana-etc` | 20260805-1 | MIT |
| `impala` | 0.9.0-1 | GPL-3.0-only |
| `inetutils` | 2.8-1 | GPL-3.0-or-later |
| `iniparser` | 4.3.2-1 | MIT |
| `intel-ucode` | 20260812-1 | LicenseRef-Intel-Microcode |
| `intltool` | 0.51.0-1 | GPL-2.0-or-later |
| `ipp-usb` | 0.9.34-1 | BSD-2-Clause |
| `iproute2` | 7.1.0-1 | GPL-2.0-or-later |
| `iso-codes` | 4.20.1-1 | LGPL-2.1-or-later |
| `iwd` | 3.12-1 | LGPL-2.1-or-later |
| `jansson` | 2.15.1-1 | MIT |
| `john` | 1.9.0.jumbo.rea6b98c-1 | GPL-2.0-or-later |
| `json-c` | 0.19-1 | MIT |
| `json-glib` | 1.10.8-1 | LGPL-2.1-or-later |
| `jsoncpp` | 1.9.8-1 | MIT |
| `kbd` | 2.10.0-1 | GPL-2.0-or-later |
| `keyutils` | 1.6.3-1 | GPL-2.0-or-later · LGPL-2.1-or-later |
| `kmod` | 34.2-1 | LGPL-2.1-or-later · GPL-2.0-or-later |
| `lazydocker` | 0.25.2-1 | MIT |
| `lazygit` | 0.66.3-1 | MIT |
| `lcms2` | 2.19.1-1 | MIT |
| `leptonica` | 1.87.0-1 | BSD-2-Clause |
| `less` | 704-1 | GPL-3.0-or-later · BSD-2-Clause |
| `libaio` | 0.3.113-1 | LGPL-2.1-or-later |
| `libarchive` | 3.8.9-1 | BSD-2-Clause |
| `libass` | 0.17.5-1 | ISC |
| `libassuan` | 3.0.2-1 | LGPL-2.1-or-later |
| `libatasmart` | 0.19-1 | LGPL-2.1-or-later |
| `libblockdev` | 3.5.0-1 | LGPL-2.1-or-later |
| `libburn` | 1.5.8-1 | GPL-2.0-or-later |
| `libbytesize` | 2.12-1 | LGPL-2.1-or-later |
| `libcanberra` | 0.30-1 | LGPL-2.1-or-later |
| `libcap` | 2.78-1 | BSD-3-Clause · GPL-2.0-only |
| `libcbor` | 0.15.0-1 | MIT |
| `libchewing` | 0.12.0-1 | LGPL-2.1-or-later |
| `libcups` | 2.4.20-2 | Apache-2.0 |
| `libcupsfilters` | 2.2.1-1 | Apache-2.0 |
| `libdbusmenu-gtk3` | 16.04.0-1 | LGPL-3.0-only OR LGPL-2.1-only |
| `libdisplay-info` | 0.4.0-1 | MIT |
| `libdrm` | 2.4.134-1 | MIT |
| `libei` | 1.6.0-1 | MIT |
| `libepoxy` | 1.5.10-1 | MIT |
| `libevdev` | 1.13.6-1 | MIT |
| `libevent` | 2.1.13-1 | BSD-3-Clause |
| `libffi` | 3.8.0-1 | MIT |
| `libfido2` | 1.17.0-1 | BSD-2-Clause |
| `libfontenc` | 1.1.9-1 | MIT |
| `libfprint` | 1.94.100-1 | LGPL-2.1-or-later |
| `libfs` | 1.0.10-1 | MIT |
| `libfyaml` | 0.9.6-1 | MIT |
| `libgcrypt` | 1.12.2-1 | LGPL-2.1-or-later |
| `libglvnd` | 1.7.0-1 | MIT |
| `libgpg-error` | 1.61-1 | LGPL-2.1-or-later |
| `libgudev` | 238-1 | LGPL-2.1-or-later |
| `libgusb` | 0.4.9-1 | LGPL-2.1-or-later |
| `libhangul` | 0.2.0-2 | LGPL-2.1-or-later |
| `libice` | 1.1.2-1 | MIT |
| `libidn2` | 2.3.8-1 | LGPL-3.0-or-later · GPL-2.0-or-later · GPL-3.0-or-later |
| `libime` | 1.1.17-1 | LGPL-2.1-or-later |
| `libinih` | 62-1 | BSD-3-Clause |
| `libinput` | 1.31.3-1 | MIT |
| `libisoburn` | 1.5.8.pl02-1 | GPL-2.0-or-later |
| `libisofs` | 1.5.8.pl02-1 | GPL-2.0-or-later |
| `libjpeg-turbo` | 3.2.0-1 | BSD-3-Clause AND IJG AND Zlib |
| `libjxl` | 0.12.0-1 | BSD-3-Clause |
| `libksba` | 1.8.0-1 | LGPL-3.0-or-later · GPL-2.0-or-later |
| `libmnl` | 1.0.5-1 | LGPL-2.1-or-later |
| `libndp` | 1.9-1 | LGPL-2.1-or-later |
| `libnftnl` | 1.3.2-1 | GPL-2.0-or-later |
| `libnl` | 3.12.0-1 | LGPL-2.1-only |
| `libnotify` | 0.8.8-1 | LGPL-2.1-or-later |
| `libnvme` | 1.16.2-1 | LGPL-2.1-or-later |
| `libogg` | 1.3.6-1 | BSD-3-Clause |
| `libpcap` | 1.10.6-1 | BSD-3-Clause |
| `libpciaccess` | 0.19-1 | MIT |
| `libpipeline` | 1.5.8-1 | GPL-3.0-or-later |
| `libplacebo` | 7.387.0-1 | LGPL-2.1-or-later |
| `libpng` | 1.6.58-1 | libpng-2.0 |
| `libppd` | 2.1.1-1 | Apache-2.0 |
| `libpsl` | 0.23.3-1 | MIT |
| `librsvg` | 2.62.3-1 | LGPL-2.1-or-later |
| `libseccomp` | 2.6.1-1 | LGPL-2.1-only |
| `libsigcpp2` | 2.12.1-1 | LGPL-2.1-or-later |
| `libslirp` | 4.9.7-1 | BSD-3-Clause |
| `libsm` | 1.2.6-1 | MIT |
| `libtasn1` | 4.21.0-1 | LGPL-2.1-or-later · GPL-3.0-or-later |
| `libtirpc` | 1.3.7-1 | BSD-3-Clause |
| `libtool` | 2.6.2-1 | GPL-2.0-or-later · LGPL-2.1-or-later |
| `libunistring` | 1.4.2-1 | LGPL-3.0-or-later · GPL-2.0-or-later |
| `libusb` | 1.0.30-1 | LGPL-2.1-or-later |
| `libuv` | 1.52.1-1 | MIT AND CC-BY-4.0 |
| `libva` | 2.24.1-1 | MIT |
| `libvorbis` | 1.3.7-1 | BSD-3-Clause |
| `libwebp` | 1.6.0-1 | BSD-3-Clause |
| `libx11` | 1.8.13-1 | MIT |
| `libxau` | 1.0.12-1 | MIT |
| `libxaw` | 1.0.16-1 | MIT |
| `libxcb` | 1.17.0-1 | MIT |
| `libxcomposite` | 0.4.7-1 | MIT |
| `libxcrypt` | 4.5.2-1 | LGPL-2.1-or-later |
| `libxcursor` | 1.2.3-1 | MIT |
| `libxcvt` | 0.1.3-1 | MIT |
| `libxdamage` | 1.1.7-1 | MIT |
| `libxdmcp` | 1.1.5-1 | MIT |
| `libxext` | 1.3.7-1 | MIT |
| `libxfce4ui` | 4.20.2-1 | LGPL-2.0-or-later |
| `libxfce4util` | 4.20.1-1 | LGPL-2.0-or-later |
| `libxfixes` | 6.0.2-1 | MIT |
| `libxfont2` | 2.0.9-1 | MIT |
| `libxft` | 2.3.9-1 | MIT |
| `libxi` | 1.8.3-1 | MIT |
| `libxinerama` | 1.1.6-1 | MIT |
| `libxkbcommon` | 1.13.2-1 | MIT |
| `libxkbfile` | 1.2.0-1 | MIT |
| `libxml2` | 2.15.3-1 | MIT |
| `libxmlb` | 0.3.30-1 | LGPL-2.1-or-later |
| `libxmu` | 1.3.1-1 | MIT |
| `libxpm` | 3.5.19-1 | MIT |
| `libxpresent` | 1.0.2-1 | MIT |
| `libxrandr` | 1.5.5-1 | MIT |
| `libxrender` | 0.9.12-1 | MIT |
| `libxres` | 1.2.3-1 | MIT |
| `libxshmfence` | 1.3.3-1 | MIT |
| `libxslt` | 1.1.45-1 | MIT |
| `libxss` | 1.2.5-1 | MIT |
| `libxt` | 1.3.1-1 | MIT |
| `libxtst` | 1.2.5-1 | MIT |
| `libxv` | 1.0.13-1 | MIT |
| `libxvmc` | 1.0.15-1 | MIT |
| `libxxf86dga` | 1.1.7-1 | MIT |
| `libxxf86vm` | 1.1.7-1 | MIT |
| `libzip` | 1.11.4-1 | BSD-3-Clause |
| `linux-api-headers` | 7.3.5-1 | GPL-2.0-only |
| `linux-firmware` | 20261019-1 | LicenseRef-linux-firmware · GPL-2.0-only |
| `linux-naranjos` | 7.3.5-2 | GPL-2.0-only |
| `linux-pam` | 1.7.2-2 | GPL-2.0-only · BSD-3-Clause |
| `llama.cpp` | 1.2.0-1 | MIT |
| `llvm` | 22.1.8-1 | Apache-2.0 WITH LLVM-exception |
| `lua` | 5.4.8-1 | MIT |
| `lvm2` | 2.03.42-1 | GPL-2.0-only · LGPL-2.1-only |
| `lynis` | 3.1.7-1 | GPL-3.0-only |
| `lz4` | 1.10.0-1 | BSD-2-Clause · GPL-2.0-or-later |
| `m4` | 1.4.21-1 | GPL-3.0-or-later |
| `make` | 4.4.1-1 | GPL-3.0-or-later |
| `make-ca` | 1.16.1-1 | MIT · GPL-3.0-or-later |
| `mako` | 1.11.0-1 | MIT |
| `man-db` | 2.13.1-1 | GPL-2.0-or-later |
| `man-pages` | 6.18-1 | LicenseRef-man-pages |
| `mesa` | 26.1.7-2 | MIT AND BSD-3-Clause AND SGI-B-2.0 |
| `meson` | 1.12.0-1 | Apache-2.0 |
| `mise` | 2026.11.14-1 | MIT |
| `mpc` | 1.4.1-2 | LGPL-3.0-or-later |
| `mpdecimal` | 4.0.1-1 | BSD-2-Clause |
| `mpfr` | 4.2.2-1 | LGPL-3.0-or-later |
| `mpv` | 0.42.0-1 | GPL-2.0-or-later |
| `mpvpaper` | 1.9-1 | GPL-3.0-or-later |
| `mtdev` | 1.1.7-1 | MIT |
| `muparser` | 2.3.5-1 | BSD-2-Clause |
| `nano` | 9.2-1 | GPL-3.0-or-later |
| `naranjos-adornos` | 0.4.0-2 | GPL-3.0-or-later |
| `naranjos-arranque` | 0.3.7-3 | GPL-3.0-or-later |
| `naranjos-asistente` | 0.1.0-1 | GPL-3.0-or-later |
| `naranjos-base` | 13.1-14 | GPL-3.0-or-later |
| `naranjos-ciber` | 1.0.0-1 | GPL-3.0-or-later |
| `naranjos-contenedores` | 1.1.0-1 | GPL-3.0-or-later |
| `naranjos-cursor` | 0.2.0-1 | GPL-3.0-or-later |
| `naranjos-entorno` | 0.2.0-1 | GPL-3.0-or-later |
| `naranjos-escritorio` | 0.18.9-3 | GPL-3.0-or-later · Unicode-3.0 |
| `naranjos-fondos` | 0.5.1-1 | CC-BY-SA-4.0 |
| `naranjos-fotos` | 0.1.3-1 | GPL-3.0-or-later |
| `naranjos-gajos` | 0.2.2-1 | GPL-3.0-or-later |
| `naranjos-ganchos` | 0.2.1-1 | GPL-3.0-or-later |
| `naranjos-idiomas` | 0.1.27-9 | GPL-3.0-or-later |
| `naranjos-impresion` | 0.2.0-1 | GPL-3.0-or-later |
| `naranjos-initramfs` | 0.7.1-1 | GPL-3.0-or-later |
| `naranjos-instalador` | 0.3.7-1 | GPL-3.0-or-later |
| `naranjos-keyring` | 20261125-1 | GPL-3.0-or-later |
| `naranjos-licencias` | 20261204-43 | GPL-3.0-or-later |
| `naranjos-ocr-datos` | 4.1.0-1 | Apache-2.0 |
| `naranjos-peel` | 0.5.8-1 | GPL-3.0-or-later |
| `naranjos-plymouth` | 1.0.0-1 | CC-BY-SA-4.0 |
| `naranjos-portales` | 0.1.0-2 | GPL-3.0-or-later |
| `naranjos-red` | 0.2.0-1 | GPL-3.0-or-later |
| `naranjos-shim` | 15.8-1 | BSD-2-Clause |
| `naranjos-shim16` | 16.1-1 | BSD-2-Clause |
| `naranjos-temas` | 0.4.3-1 | GPL-3.0-or-later |
| `naranjos-zsh` | 0.3.2-1 | GPL-3.0-or-later |
| `nasm` | 3.02-1 | BSD-2-Clause |
| `ncurses` | 6.6-1 | MIT-open-group |
| `neovim` | 0.12.6-1 | Apache-2.0 · Vim |
| `netavark` | 2.1.0-1 | Apache-2.0 |
| `networkmanager` | 1.58.1-1 | GPL-2.0-or-later · LGPL-2.1-or-later |
| `nftables` | 1.1.7-1 | GPL-2.0-only |
| `nghttp2` | 1.70.0-1 | MIT |
| `ninja` | 1.13.2-1 | Apache-2.0 |
| `nlohmann-json` | 3.12.0-1 | MIT |
| `nmap` | 7.992-1 | LicenseRef-NPSL |
| `npth` | 1.8-1 | LGPL-2.1-or-later |
| `nspr` | 4.41-1 | MPL-2.0 |
| `nss` | 3.130-2 | MPL-2.0 |
| `ntbtls` | 0.3.2-1 | LGPL-2.1-or-later |
| `ntfs-3g` | 2026.2.25-1 | GPL-2.0-or-later · LGPL-2.0-or-later |
| `nvidia-open` | 620.73.04-3 | MIT · GPL-2.0-only |
| `nvidia-utils` | 620.73.04-2 | LicenseRef-NVIDIA |
| `nwg-dock-hyprland` | 0.4.11-1 | MIT |
| `opencc` | 1.4.2-1 | Apache-2.0 |
| `openssh` | 10.6p2-1 | SSH-OpenSSH |
| `openssl` | 4.0.3-1 | Apache-2.0 |
| `ostree` | 2026.4-1 | LGPL-2.0-or-later |
| `p11-kit` | 0.26.5-1 | BSD-3-Clause |
| `pacman` | 7.1.0-2 | GPL-2.0-or-later |
| `pam-u2f` | 1.4.0-1 | BSD-2-Clause |
| `pango` | 1.58.2-1 | LGPL-2.1-or-later |
| `pangomm` | 2.46.5-1 | LGPL-2.1-or-later |
| `papirus-icon-theme` | 20260801-1 | GPL-3.0-only |
| `passt` | 2026_10_02.cba3570-1 | GPL-2.0-or-later · BSD-3-Clause |
| `patch` | 2.8-1 | GPL-3.0-or-later |
| `pciutils` | 3.15.0-1 | GPL-2.0-or-later |
| `pcre2` | 10.47-1 | BSD-3-Clause |
| `pdfio` | 1.6.7-1 | Apache-2.0 |
| `perl` | 5.44.0-1 | GPL-1.0-or-later · Artistic-1.0-Perl |
| `perl-xml-parser` | 2.47-1 | Artistic-1.0-Perl OR GPL-1.0-or-later |
| `pinentry` | 1.3.3-1 | GPL-2.0-or-later |
| `pipewire` | 1.6.8-2 | MIT |
| `pixman` | 0.46.4-1 | MIT |
| `pkgconf` | 3.0.5-2 | ISC |
| `playerctl` | 2.4.1-1 | LGPL-3.0-or-later |
| `plymouth` | 24.004.60-1 | GPL-2.0-or-later |
| `podman` | 6.2.1-1 | Apache-2.0 |
| `polkit` | 127-1 | LGPL-2.0-or-later |
| `popt` | 1.19-1 | MIT |
| `portaudio` | 19.7.0-1 | MIT |
| `procps-ng` | 4.0.7-2 | GPL-2.0-or-later · LGPL-2.1-or-later |
| `psmisc` | 23.7-1 | GPL-2.0-or-later |
| `pugixml` | 1.16-1 | MIT |
| `python` | 3.14.7-2 | PSF-2.0 |
| `python-attrs` | 26.1.0-1 | MIT |
| `python-flit-core` | 4.0.2-1 | BSD-3-Clause |
| `python-jinja` | 3.1.6-1 | BSD-3-Clause |
| `python-mako` | 1.4.1-1 | MIT |
| `python-markdown` | 3.11.4-1 | BSD-3-Clause |
| `python-markupsafe` | 3.0.3-1 | BSD-3-Clause |
| `python-packaging` | 26.3-1 | Apache-2.0 |
| `python-pyparsing` | 3.3.3-1 | MIT |
| `python-setuptools` | 84.0.0-1 | MIT |
| `python-wheel` | 0.48.0-1 | MIT |
| `python-yaml` | 6.0.3-1 | MIT |
| `qemu` | 11.1.4-2 | GPL-2.0-only · LGPL-2.1-only · MIT · BSD-2-Clause |
| `qt6-base` | 6.8.3-1 | LGPL-3.0-only · GPL-2.0-only · GPL-3.0-only |
| `qt6-scxml` | 6.8.3-1 | LGPL-3.0-only · GPL-2.0-only · GPL-3.0-only |
| `qt6-tools` | 6.8.3-1 | LGPL-3.0-only · GPL-2.0-only · GPL-3.0-only |
| `re2` | 2025.11.05-1 | BSD-3-Clause |
| `readline` | 8.3-1 | GPL-3.0-or-later |
| `restic` | 0.19.1-1 | BSD-2-Clause |
| `ripgrep` | 16.0.0-1 | Unlicense OR MIT |
| `rsync` | 3.5.2-1 | GPL-3.0-or-later |
| `rtkit` | 0.13-1 | GPL-3.0-or-later · MIT |
| `rust` | 1.97.1-1 | Apache-2.0 OR MIT |
| `sbc` | 2.2-1 | GPL-2.0-or-later AND LGPL-2.1-or-later |
| `sbsigntools` | 0.9.5-1 | GPL-3.0-or-later |
| `scdoc` | 1.11.5-1 | MIT |
| `sdbus-cpp` | 2.3.1-1 | LGPL-2.1-only |
| `seatd` | 0.9.3-1 | MIT |
| `sed` | 4.10-1 | GPL-3.0-or-later |
| `shadow` | 4.20.2-1 | BSD-3-Clause |
| `shared-mime-info` | 2.5.1-1 | GPL-2.0-or-later |
| `slurp` | 1.5.0-1 | MIT |
| `sof-firmware` | 2026.09.2-1 | BSD-3-Clause · LicenseRef-Intel-SOF |
| `spdlog` | 1.17.0-1 | MIT |
| `spirv-headers` | 1.4.357.0-1 | MIT |
| `spirv-llvm-translator` | 22.1.5-1 | NCSA |
| `spirv-tools` | 1.4.357.0-1 | Apache-2.0 |
| `sqlite` | 3.53.4-1 | blessing |
| `sqlmap` | 1.10.11-1 | GPL-2.0-or-later |
| `squashfs-tools` | 4.7.5-1 | GPL-2.0-or-later |
| `sudo` | 1.9.17p2-1 | ISC |
| `swappy` | 1.8.0-1 | MIT |
| `syncthing` | 2.1.7-1 | MPL-2.0 |
| `systemd` | 261.2-1 | GPL-2.0-or-later · LGPL-2.1-or-later |
| `tailscale` | 1.106.1-1 | BSD-3-Clause |
| `tar` | 1.35-1 | GPL-3.0-or-later |
| `tcl` | 8.6.18-1 | TCL |
| `tcpdump` | 4.99.6-1 | BSD-3-Clause |
| `tesseract` | 5.5.4-1 | Apache-2.0 |
| `texinfo` | 7.3-1 | GPL-3.0-or-later |
| `thunar` | 4.20.9-2 | GPL-2.0-or-later · LGPL-2.0-or-later |
| `thunar-volman` | 4.20.0-1 | GPL-2.0-or-later |
| `tllist` | 1.1.0-1 | MIT |
| `tmux` | 3.8-1 | ISC |
| `tomlplusplus` | 3.4.0-1 | MIT |
| `ttf-dejavu` | 2.37-1 | Bitstream-Vera |
| `ttf-jetbrains-mono-nerd` | 3.5.1-1 | OFL-1.1 · MIT |
| `ttf-noto-sans-cjk` | 2.004-1 | OFL-1.1 |
| `tuigreet` | 0.11.1-1 | GPL-3.0-only |
| `tumbler` | 4.20.2-1 | GPL-2.0-or-later |
| `tzdata` | 2026c-1 | LicenseRef-Public-Domain |
| `udisks2` | 2.11.2-1 | GPL-2.0-or-later · LGPL-2.0-or-later |
| `util-linux` | 2.42.2-1 | GPL-2.0-or-later · LGPL-2.1-or-later · BSD-3-Clause |
| `vim` | 9.2.1025-1 | Vim |
| `virtualbox` | 7.2.22-1 | GPL-3.0-only · CDDL-1.0 |
| `vulkan-headers` | 1.4.357.0-1 | Apache-2.0 OR MIT |
| `vulkan-icd-loader` | 1.4.357.0-1 | Apache-2.0 |
| `waybar` | 0.16.0-4 | MIT |
| `wayland` | 1.26.0-1 | MIT |
| `wayland-protocols` | 1.49-1 | MIT |
| `waypipe` | 0.11.3-1 | GPL-3.0-or-later |
| `wf-recorder` | 0.6.0-2 | MIT |
| `wget` | 1.25.0-1 | GPL-3.0-or-later |
| `which` | 2.25-1 | GPL-3.0-or-later |
| `whisper-cpp` | 1.9.6-1 | MIT |
| `whisper-modelo-base` | 1.0-1 | MIT |
| `wireguard-tools` | 1.0.20260223-1 | GPL-2.0-only |
| `wireless-regdb` | 2026.09.03-1 | ISC |
| `wiremix` | 0.11.0-1 | MIT OR Apache-2.0 |
| `wireplumber` | 0.5.15-1 | MIT |
| `wl-clipboard` | 2.3.0-1 | GPL-3.0-or-later |
| `wtype` | 0.5-1 | MIT |
| `x264` | 20250815-1 | GPL-2.0-or-later |
| `xcb-proto` | 1.17.0-1 | MIT |
| `xcb-util` | 0.4.1-1 | MIT |
| `xcb-util-cursor` | 0.1.6-1 | MIT |
| `xcb-util-errors` | 1.0.1-1 | MIT |
| `xcb-util-image` | 0.4.1-1 | MIT |
| `xcb-util-keysyms` | 0.4.1-1 | MIT |
| `xcb-util-renderutil` | 0.3.10-1 | MIT |
| `xcb-util-wm` | 0.4.2-1 | MIT |
| `xdg-dbus-proxy` | 0.1.6-1 | LGPL-2.1-or-later |
| `xdg-desktop-portal` | 1.22.1-1 | LGPL-2.1-or-later |
| `xdg-desktop-portal-gtk` | 1.15.3-1 | LGPL-2.1-or-later |
| `xdg-desktop-portal-wlr` | 0.8.4-1 | MIT |
| `xdg-utils` | 1.2.1-1 | MIT |
| `xfconf` | 4.20.0-1 | GPL-2.0-or-later |
| `xkeyboard-config` | 2.48-1 | MIT |
| `xorg-font-util` | 1.4.2-1 | MIT |
| `xorg-util-macros` | 1.20.2-1 | MIT |
| `xorg-xkbcomp` | 1.5.0-1 | MIT |
| `xorg-xwayland` | 24.1.13-1 | MIT |
| `xorgproto` | 2025.1-1 | MIT |
| `xtrans` | 1.6.0-1 | MIT |
| `xz` | 5.8.4-1 | 0BSD · GPL-2.0-or-later · LGPL-2.1-or-later |
| `zlib` | 1.3.2-1 | Zlib |
| `zoxide` | 0.10.0-1 | MIT |
| `zsh` | 5.9.2-1 | MIT-Modern-Variant |
| `zsh-autosuggestions` | 0.7.1-1 | MIT |
| `zsh-syntax-highlighting` | 0.8.0-1 | BSD-3-Clause |
| `zstd` | 1.5.7-1 | BSD-3-Clause · GPL-2.0-only |
| `zumo` | 0.4.0-1 | GPL-3.0-or-later |
| `zxing-cpp` | 3.2.0-1 | Apache-2.0 |

### Licencias «LicenseRef»

- `LicenseRef-linux-firmware`: varias licencias de fabricantes que permiten redistribuir el firmware (ver WHENCE y LICENSES en el paquete)
- `LicenseRef-Intel-SOF`: licencia de Intel para el firmware de sonido SOF (redistribuible)
- `LicenseRef-Intel-Microcode`: licencia de Intel para el microcódigo (redistribuible sin modificar)
- `LicenseRef-Public-Domain`: dominio público
- `LicenseRef-expect`: licencia propia de Expect (libre, tipo BSD; ver license.terms)
- `LicenseRef-man-pages`: licencias libres variadas de las páginas man (ver el paquete)
- `LicenseRef-NVIDIA`: licencia de NVIDIA para la parte de usuario de su controlador (redistribuible; ver el texto en el paquete)
- `LicenseRef-NPSL`: Nmap Public Source License, la licencia propia de Nmap (basada en la GPLv2 con condiciones añadidas; ver LICENSE en el paquete)
