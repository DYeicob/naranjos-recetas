#!/bin/bash
# NaranjOS — publicar el repositorio y el código fuente en GitHub (en NaranjOS, tu usuario, SIN sudo)
#     bash herramientas/publica-repo.sh            → solo mira y cuenta (no cambia nada en GitHub)
#     bash herramientas/publica-repo.sh --sube     → sube lo nuevo y quita lo que ya no está
# Sincroniza dos Releases de DYeicob/naranjos-recetas con tu equipo:
#   · naranjos-core     ← /srv/zumo/naranjos-core   (paquetes .pkg.tar.zst, sus .sig, y la base .db/.files)
#   · naranjos-fuentes  ← /srv/zumo/naranjos-fuentes (<receta>-<versión>.src.tar.gz; hazlos antes con herramientas/fuentes.sh)
# Si la Release se acerca a los 1000 ficheros que admite GitHub, se quita antes lo viejo para que quepa lo nuevo.
# Los paquetes se suben primero y la base .db al final, para que ningún equipo vea una base que apunte a algo que aún no está.
set -uo pipefail
O=$'\e[1;38;5;208m'; G=$'\e[1;32m'; R=$'\e[1;31m'; A=$'\e[1;33m'; Z=$'\e[0m'
say(){ echo "${O}[NaranjOS]${Z} $*"; }
die(){ echo "${R}[NaranjOS] ERROR:${Z} $*" >&2; exit 1; }
SUBE=0; [ "${1:-}" = --sube ] && SUBE=1
GH=DYeicob/naranjos-recetas
CORE=${ZUMO_REPO:-/srv/zumo/naranjos-core}; FUE=${NARANJOS_FUENTES:-/srv/zumo/naranjos-fuentes}
[ "$(id -u)" != 0 ] || die "Sin sudo, por favor."
command -v gh >/dev/null || die "Falta gh (zumo instala github-cli)."
gh auth status >/dev/null 2>&1 || die "No has iniciado sesión en GitHub:  gh auth login"

# sincroniza una carpeta con una Release: sincroniza <etiqueta> <carpeta> <patrón de ficheros> <nombres que se suben siempre>
sincroniza(){
  local tag="$1" dir="$2" pat="$3" siempre="$4" id n s f
  [ -d "$dir" ] || { echo "  (no existe $dir: me lo salto)"; return 0; }
  say "Release «$tag» ← $dir"
  gh release view "$tag" --repo "$GH" >/dev/null 2>&1 || {
    [ $SUBE = 1 ] && gh release create "$tag" --repo "$GH" --title "$tag" --notes "Repositorio de NaranjOS (lo gestiona zumo)." --prerelease=false >/dev/null \
      || { echo "  La Release «$tag» no existe (con --sube se crea)."; return 0; }; }
  id=$(gh api "repos/$GH/releases/tags/$tag" -q .id 2>/dev/null) || { echo "  No pude leer la Release «$tag» (¿se creará con --sube?)"; return 0; }
  declare -A rem=() loc=()
  while IFS=$'\t' read -r n s; do [ -n "$n" ] && rem[$n]=$s; done < <(gh api --paginate "repos/$GH/releases/$id/assets?per_page=100" -q '.[] | [.name, .size] | @tsv')
  while IFS= read -r f; do n=$(basename "$f"); [ -f "$f" ] && loc[$n]=$(stat -L -c %s "$f"); done < <(find "$dir" -maxdepth 1 \( -type f -o -type l \) -name "$pat" ! -name '*.old' ! -name '*.old.*' ! -name '*.part' 2>/dev/null | sort)
  [ ${#loc[@]} -gt 0 ] || { echo "  Aquí no hay nada que publicar."; return 0; }
  local subir=() quitar=() k
  for k in "${!loc[@]}"; do
    if [ -z "${rem[$k]:-}" ] || [ "${rem[$k]}" != "${loc[$k]}" ] || [[ " $siempre " == *" $k "* ]]; then subir+=("$k"); fi
  done
  for k in "${!rem[@]}"; do [ -z "${loc[$k]:-}" ] && quitar+=("$k"); done
  echo "  En tu equipo: ${#loc[@]} ficheros · en GitHub: ${#rem[@]} · por subir: ${#subir[@]} · por quitar: ${#quitar[@]}"
  [ ${#subir[@]} -gt 0 ] && printf '    sube  %s\n' $(printf '%s\n' "${subir[@]}" | sort | head -30)
  [ ${#quitar[@]} -gt 0 ] && printf '    quita %s\n' $(printf '%s\n' "${quitar[@]}" | sort | head -30)
  [ $SUBE = 1 ] || return 0
  # freno de seguridad: no se borra la mitad de una Release por un error
  if [ ${#rem[@]} -gt 20 ] && [ ${#quitar[@]} -gt $(( ${#rem[@]} / 2 )) ]; then die "Iba a quitar ${#quitar[@]} de ${#rem[@]} ficheros de «$tag»: no lo hago. Revisa $dir"; fi
  # GitHub admite 1000 ficheros por Release: si con lo nuevo se pasaría, se quita antes lo viejo (y si ni así cabe, no se toca nada)
  local nuevos=0
  for k in "${subir[@]}"; do [ -z "${rem[$k]:-}" ] && nuevos=$((nuevos+1)); done
  if [ $(( ${#rem[@]} + nuevos )) -gt 1000 ]; then
    [ $(( ${#rem[@]} + nuevos - ${#quitar[@]} )) -le 1000 ] \
      || die "«$tag» no cabe: GitHub admite 1000 ficheros por Release y harían falta $(( ${#rem[@]} + nuevos - ${#quitar[@]} )). Hay que repartir el repositorio en dos Releases."
    echo "  «$tag» pasaría de 1000 ficheros: quito antes lo viejo."
    for k in "${quitar[@]}"; do gh release delete-asset "$tag" "$k" --repo "$GH" -y >/dev/null 2>&1 && echo "  ✗ $k"; done
    quitar=()
  fi
  # primero los paquetes y firmas, luego la base
  local orden=() base=()
  while IFS= read -r k; do case "$k" in *.db|*.db.*|*.files|*.files.*) base+=("$k") ;; *) orden+=("$k") ;; esac; done < <(printf "%s\n" "${subir[@]}" | sort)
  for k in "${orden[@]}" "${base[@]}"; do
    [ -n "$k" ] || continue
    for i in 1 2 3; do gh release upload "$tag" "$dir/$k" --repo "$GH" --clobber >/dev/null 2>&1 && break; [ $i = 3 ] && die "No pude subir $k"; sleep 8; done
    echo "  ↑ $k"
  done
  for k in "${quitar[@]}"; do gh release delete-asset "$tag" "$k" --repo "$GH" -y >/dev/null 2>&1 && echo "  ✗ $k"; done
  echo "${G}✔${Z} «$tag» al día"
}

sincroniza naranjos-core "$CORE" '*' "naranjos-core.db naranjos-core.db.sig naranjos-core.db.tar.zst naranjos-core.db.tar.zst.sig naranjos-core.files naranjos-core.files.sig naranjos-core.files.tar.zst naranjos-core.files.tar.zst.sig"
sincroniza naranjos-fuentes "$FUE" '*.src.tar.gz' ""
[ $SUBE = 1 ] || { echo; say "Eso era solo mirar. Para publicar de verdad:  bash herramientas/publica-repo.sh --sube"; }
