#!/bin/bash
# NaranjOS · publicar la ISO en GitHub Releases (en NaranjOS, como tu usuario, SIN sudo)
#     bash herramientas/publica-iso.sh --pruebas     → Release APARTE «naranjos-<versión>-pruebas» (pre-release); NO toca la oficial
#     bash herramientas/publica-iso.sh --oficial     → Release «naranjos-<versión>» como versión oficial («Latest»); sustituye la ISO oficial
#     bash herramientas/publica-iso.sh               → sin opción: se niega (elige una de las dos)
# Sube: la ISO, su .sha256, la firma .sha256.asc (si la hiciste en haz-iso) y la lista de paquetes con sus licencias.
# Antes, para que los equipos instalados puedan actualizarse:  bash herramientas/publica-repo.sh --sube
set -euo pipefail
O=$'\e[1;38;5;208m'; G=$'\e[1;32m'; R=$'\e[1;31m'; Z=$'\e[0m'
say(){ echo "${O}[NaranjOS]${Z} $*"; }
die(){ echo "${R}[NaranjOS] ERROR:${Z} $*" >&2; exit 1; }
GH_USER=DYeicob; REPO=naranjos-recetas; FPR=24D20F18D4A51E6B5222A5A2FCCC1B88ED9963AD
OFICIAL=0; PRUEBAS=0
case "${1:-}" in
  --oficial) OFICIAL=1 ;;
  --pruebas) PRUEBAS=1 ;;
  *) die "Elige:  --pruebas (Release aparte, la oficial no se toca)  o  --oficial (sustituye la ISO oficial)" ;;
esac
[ "$(id -u)" != 0 ] || die "Ejecútalo SIN sudo."
command -v gh >/dev/null || die "Falta gh:  zumo instala github-cli  y  gh auth login"
gh auth status >/dev/null 2>&1 || die "No has iniciado sesión en GitHub:  gh auth login"
DIR=$HOME/naranjos-iso; [ -d "$DIR" ] || die "No encuentro $DIR (haz antes la ISO: bash herramientas/haz-iso.sh)"
ISO=$(ls -t "$DIR"/naranjos-*-x86_64.iso 2>/dev/null | head -n1); [ -s "$ISO" ] || die "No hay ISO en $DIR"
N=$(basename "$ISO" .iso); VER=${N#naranjos-}; VER=${VER%-x86_64}; TAG="naranjos-$VER"; [ "$PRUEBAS" = 1 ] && TAG="naranjos-$VER-pruebas"
say "Comprobando $N…"
( cd "$DIR" && sha256sum -c "$N.iso.sha256" >/dev/null ) || die "La ISO no coincide con su .sha256"
[ "$(stat -c %s "$ISO")" -lt 2147483648 ] || die "La ISO pasa de 2 GB: GitHub no la acepta"
FICH=("$ISO" "$DIR/$N.iso.sha256"); [ -e "$DIR/$N.iso.sha256.asc" ] && FICH+=("$DIR/$N.iso.sha256.asc"); [ -e "$DIR/$N.paquetes.tsv" ] && FICH+=("$DIR/$N.paquetes.tsv")
[ -e "$DIR/$N.iso.sha256.asc" ] || echo "  (sin firma .asc: en NaranjOS, gpg -u $FPR -ab $DIR/$N.iso.sha256)"
AVISO_PRUEBAS=""
[ "$PRUEBAS" = 1 ] && AVISO_PRUEBAS="**VERSIÓN DE PRUEBAS.** Más nueva que la oficial (\`naranjos-$VER\`), pero todavía sin confirmar en otros equipos. Si la pruebas, cuéntanos cómo te fue en un issue."
NOTAS=$(mktemp); cat > "$NOTAS" << FIN
$AVISO_PRUEBAS
NaranjOS $VER para PC x86_64 con UEFI (Secure Boot incluido).

**Cómo empezar:** graba la ISO en un USB (en Linux: \`naranjos-graba-usb.sh\` o \`dd\`; en Windows: Rufus en modo DD), arranca desde él y elige «Probar NaranjOS». Para instalar: Super + Espacio → «Instalar NaranjOS».

**Comprobar la descarga:** \`sha256sum -c $N.iso.sha256\`. La suma va firmada con la clave de NaranjOS \`$FPR\`: \`gpg --verify $N.iso.sha256.asc\`.

**Código fuente y licencias:** cada paquete está en la Release \`naranjos-fuentes\`; la lista de paquetes de esta ISO, con su licencia, en \`$N.paquetes.tsv\`. Recetas: este repositorio.

NaranjOS está hecho con ayuda de IA (ver AVISO-LEGAL.md). Sin garantía de ningún tipo.
FIN
if ! gh release view "$TAG" --repo "$GH_USER/$REPO" >/dev/null 2>&1; then
  if [ "$OFICIAL" = 1 ]; then gh release create "$TAG" --repo "$GH_USER/$REPO" --title "NaranjOS $VER" --notes-file "$NOTAS" --latest
  else gh release create "$TAG" --repo "$GH_USER/$REPO" --title "NaranjOS $VER (pruebas)" --notes-file "$NOTAS" --prerelease; fi
fi
for f in "${FICH[@]}"; do
  say "Subiendo $(basename "$f") ($(du -h "$f" | cut -f1))…"
  for i in 1 2 3; do gh release upload "$TAG" "$f" --repo "$GH_USER/$REPO" --clobber && break; [ $i = 3 ] && die "No pude subir $(basename "$f")"; sleep 10; done
done
rm -f "$NOTAS"
echo "${G}✔${Z} https://github.com/$GH_USER/$REPO/releases/tag/$TAG"
