#!/bin/bash
# NaranjOS — fase 6i: el código fuente de cada paquete (GPL) y los textos de sus licencias
#   bash herramientas/fuentes.sh            (en NaranjOS, con tu usuario, SIN sudo)
# Por cada receta con paquete en el repo (/srv/zumo/naranjos-core):
#   · /srv/zumo/naranjos-fuentes/<receta>-<versión>.src.tar.gz  (makepkg --allsource: receta + parches + fuente original)
#   · /srv/zumo/naranjos-fuentes/licencias/<receta>/…            (COPYING, LICENSE… sacados de la fuente original)
# Salta lo que ya está hecho en la misma versión y borra las versiones viejas. Luego
# herramientas/publica-repo.sh --sube lo publica en la Release «naranjos-fuentes».
set -uo pipefail
O=$'\e[1;38;5;208m'; G=$'\e[1;32m'; R=$'\e[1;31m'; A=$'\e[1;33m'; Z=$'\e[0m'
[ "$(id -u)" != 0 ] || { echo "Sin sudo, por favor."; exit 1; }
HERRAMIENTAS=$(cd "$(dirname "$0")" && pwd)
cd "$HERRAMIENTAS/.." || exit 1
REPO=${ZUMO_REPO:-/srv/zumo/naranjos-core}
FU=${NARANJOS_FUENTES:-/srv/zumo/naranjos-fuentes}
LIC=$FU/licencias
[ -d "$REPO" ] || { echo "${R}No encuentro el repositorio $REPO${Z}"; exit 1; }
command -v bsdtar >/dev/null || { echo "${R}Falta bsdtar (libarchive)${Z}"; exit 1; }
if [ ! -d "$FU" ]; then sudo install -d -o "$(id -un)" -g "$(id -gn)" -m 755 "$FU" || exit 1; fi
mkdir -p "$LIC" || exit 1
CACHE_SRCINFO=${XDG_CACHE_HOME:-$HOME/.cache}/naranjos/srcinfo; mkdir -p "$CACHE_SRCINFO"

fallos=(); hechas=0; saltadas=0; total=0; inicio=$SECONDS
mapfile -t todas < <(ls -d */ | tr -d / | while read -r r; do [ -f "$r/PKGBUILD" ] && echo "$r"; done)
: > "$LIC/.indice.nuevo"
for r in "${todas[@]}"; do
  # makepkg --printsrcinfo es lento: se guarda por receta y solo se repite si cambia su PKGBUILD
  hs=$(sha256sum < "$r/PKGBUILD" | cut -c1-24); cs="$CACHE_SRCINFO/$r-$hs"
  if [ -s "$cs" ]; then info=$(cat "$cs")
  else
    info=$(cd "$r" && makepkg --printsrcinfo 2>/dev/null) || { fallos+=("$r (receta)"); continue; }
    rm -f "$CACHE_SRCINFO/$r-"*; printf '%s\n' "$info" > "$cs"
  fi
  base=$(awk '/^pkgbase = /{print $3; exit}' <<< "$info")
  ver=$(awk '/^\tepoch = /{e=$3":"} /^\tpkgver = /{v=$3} /^\tpkgrel = /{r=$3} END{print e v "-" r}' <<< "$info")
  lic=$(awk '/^\tlicense = /{printf "%s ", $3}' <<< "$info")
  # ¿tiene paquete en el repositorio?
  pk=$(awk '/^pkgname = /{print $3}' <<< "$info" | while read -r n; do ls "$REPO/$n-$ver-"*.pkg.tar.zst 2>/dev/null; done | head -n1)
  [ -n "$pk" ] || continue
  total=$((total + 1))
  printf '%s\t%s\t%s\n' "$base" "$ver" "${lic% }" >> "$LIC/.indice.nuevo"
  f="$FU/$base-$ver.src.tar.gz"
  if [ -s "$f" ] && [ -e "$LIC/$base/.version" ] && [ "$(cat "$LIC/$base/.version")" = "$ver" ]; then
    saltadas=$((saltadas + 1)); continue
  fi
  echo "${O}[$total]${Z} $base $ver"
  if [ ! -s "$f" ]; then
    if ! ( cd "$r" && SRCPKGDEST="$FU" makepkg --allsource -f >/dev/null 2>"$FU/.error-$base" ); then
      fallos+=("$base (mira $FU/.error-$base)"); continue
    fi
    rm -f "$FU/.error-$base"
  fi
  # versiones viejas de la misma receta
  for v in "$FU/$base"-[0-9]*.src.tar.gz; do
    [ -e "$v" ] && [ "$v" != "$f" ] && [[ "${v#"$FU/$base"-}" =~ ^[0-9][^/]*-[0-9.]+\.src\.tar\.gz$ ]] && rm -f "$v"
  done
  # textos de licencia sacados de la fuente original (herramientas/licencias.sh)
  bash "$HERRAMIENTAS/licencias.sh" "$LIC" "$f" || true
  hechas=$((hechas + 1))
done
# código fuente de lo que lleva dentro la rueda de «av» (FFmpeg, x264 y x265 son GPL): el sdist de PyPI, a la Release de fuentes
if [ -f naranjos-asistente/PKGBUILD ] && command -v curl >/dev/null && command -v python3 >/dev/null; then
  avv=$(grep -o "av-[0-9][0-9.]*-cp" naranjos-asistente/PKGBUILD | head -n1 | sed 's/^av-//; s/-cp$//')
  avf="$FU/av-sdist-$avv.src.tar.gz"
  if [ -n "$avv" ] && [ ! -s "$avf" ]; then
    echo "${O}[GPL]${Z} av $avv: código fuente de la rueda que lleva FFmpeg, x264 y x265"
    avj=$(curl -fsSL --max-time 60 "https://pypi.org/pypi/av/$avv/json" 2>/dev/null) && \
      avd=$(printf '%s' "$avj" | python3 -I -c 'import json,sys; d=json.load(sys.stdin); u=[x for x in d.get("urls",[]) if x.get("packagetype")=="sdist"]; print(u[0]["url"], u[0]["digests"]["sha256"]) if u else sys.exit(1)') && \
      curl -fsSL --max-time 600 -o "$avf.parte" "${avd%% *}" && \
      [ "$(sha256sum "$avf.parte" | cut -d' ' -f1)" = "${avd##* }" ] && mv -f "$avf.parte" "$avf" \
      || { rm -f "$avf.parte"; echo "${A}  ! No pude bajar el sdist de av $avv: repite fuentes.sh con Internet (hace falta antes de publicar la ISO).${Z}"; }
  fi
  for v in "$FU"/av-sdist-*.src.tar.gz; do [ -e "$v" ] && [ "$v" != "$avf" ] && rm -f "$v"; done
fi
# …y el de las bibliotecas que PyAV mete dentro de esa rueda (versiones que declara PyAV-Org/pyav-ffmpeg para sus ruedas).
# Se guardan como .src.tar.gz (si el original es .xz o .bz2 se recomprime: el contenido es el mismo).
fuente_gpl(){   # fuente_gpl <nombre-sin-extensión> <url>
  local base="$1" url="$2" dest="$FU/$1.src.tar.gz" tmp f
  [ -s "$dest" ] && return 0
  echo "${O}[GPL]${Z} $base"
  tmp=$(mktemp); f=$(basename "${url%%\?*}")
  if curl -fsSL --max-time 900 -o "$tmp" "$url"; then
    case "$f" in
      *.tar.gz|*.tgz) mv -f "$tmp" "$dest"; chmod 644 "$dest" ;;
      *.tar.xz)  xz -dc "$tmp" | gzip -9n > "$dest" ;;
      *.tar.bz2) bzip2 -dc "$tmp" | gzip -9n > "$dest" ;;
      *) rm -f "$tmp"; echo "${A}  ! Formato no previsto: $f${Z}"; return 1 ;;
    esac
    rm -f "$tmp"; echo "  sha256 $(sha256sum "$dest" | cut -d' ' -f1)"
  else
    rm -f "$tmp" "$dest"; echo "${A}  ! No pude bajar $url: repite fuentes.sh con Internet (hace falta antes de publicar la ISO).${Z}"
  fi
}
if [ -f naranjos-asistente/PKGBUILD ] && command -v curl >/dev/null; then
  fuente_gpl ffmpeg-9.0.2   "${GPL_FFMPEG:-https://ffmpeg.org/releases/ffmpeg-9.0.2.tar.xz}"
  fuente_gpl x264-b35605ace "${GPL_X264:-https://code.videolan.org/videolan/x264/-/archive/b35605ace3ddf7c1a5d67a2eb553f034aef41d55/x264-b35605ace3ddf7c1a5d67a2eb553f034aef41d55.tar.bz2}"
  fuente_gpl x265-4.3       "${GPL_X265:-https://bitbucket.org/multicoreware/x265_git/downloads/x265_4.3.tar.gz}"
  fuente_gpl gnutls-3.8.13  "${GPL_GNUTLS:-https://www.gnupg.org/ftp/gcrypt/gnutls/v3.8/gnutls-3.8.13.tar.xz}"
fi
mv -f "$LIC/.indice.nuevo" "$LIC/INDICE.tsv"
# licencias de recetas que ya no están
for d in "$LIC"/*/; do d=${d%/}; awk -F'\t' -v b="${d##*/}" '$1==b{f=1} END{exit !f}' "$LIC/INDICE.tsv" || rm -rf "$d"; done
sin=$(for d in "$LIC"/*/; do case "$d" in */naranjos-*/|*/zumo/) continue ;; esac
       [ -n "$(find "$d" -type f ! -name .version | head -n1)" ] || basename "$d"; done | tr '\n' ' ')
echo
echo "${G}Fuentes: $hechas nuevas, $saltadas ya estaban, $total recetas con paquete · $(du -sh "$FU" | cut -f1) en $FU · $(( (SECONDS-inicio)/60 )) min${Z}"
[ -n "$sin" ] && echo "${A}Sin texto de licencia en la fuente (lo revisa Claude):${Z} $sin"
if [ ${#fallos[@]} -gt 0 ]; then
  echo "${R}Fallaron ${#fallos[@]}:${Z}"; printf '  %s\n' "${fallos[@]}"; exit 1
fi
echo "Siguiente:  bash herramientas/publica-repo.sh --sube  (publica la Release naranjos-fuentes)"
