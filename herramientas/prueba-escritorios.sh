#!/bin/bash
# NaranjOS — prueba de «escritorios que se quedan con su monitor» con monitores virtuales.
#   bash herramientas/prueba-escritorios.sh [ruta/naranjos.lua]
# Hace falta estar DENTRO de una sesión gráfica Wayland (por ejemplo, tu Hyprland): arranca un Hyprland ANIDADO
# (una ventana) con un HOME y un XDG_RUNTIME_DIR de usar y tirar, así que no toca tu sesión ni tu configuración.
# Dentro crea monitores virtuales (hyprctl output create headless), abre ventanas de verdad, desenchufa y vuelve
# a enchufar monitores, y comprueba que cada monitor conserva SUS escritorios.
# Necesita: Hyprland, hyprctl, python3 y una terminal Wayland (foot, kitty o alacritty).
set -u
LUA=$(readlink -f "${1:-$(dirname "$0")/../naranjos-escritorio/naranjos.lua}")
[ -r "$LUA" ] || { echo "No encuentro $LUA"; exit 2; }
[ -n "${WAYLAND_DISPLAY:-}" ] || { echo "Hace falta una sesión Wayland desde la que anidar Hyprland."; exit 2; }
for c in Hyprland hyprctl python3; do command -v $c >/dev/null || { echo "Falta $c"; exit 2; }; done
TERM_CMD=""; for t in foot kitty alacritty; do command -v $t >/dev/null && { TERM_CMD=$t; break; }; done
[ -n "$TERM_CMD" ] || { echo "Falta una terminal Wayland (foot, kitty o alacritty)."; exit 2; }

PADRE=${WAYLAND_DISPLAY}; case $PADRE in /*) ;; *) PADRE=${XDG_RUNTIME_DIR:-/run/user/$(id -u)}/$PADRE ;; esac
# el directorio de ejecución es corto a propósito: los sockets de Unix no admiten rutas de más de 107 caracteres
RUN=$(mktemp -d /tmp/hlt.XXXXXX); H=$(mktemp -d /tmp/hlh.XXXXXX); chmod 700 "$RUN"
mkdir -p "$H/.config/naranjos"
HLPID=""
mata(){ pkill -9 -f -- "Hyprland -c $H/prueba.lua" 2>/dev/null; true; }   # Hyprland deja un proceso hijo: se mata por su configuración
limpia(){ mata; sleep 0.5; rm -rf "$RUN" "$H"; }
trap limpia EXIT

# configuración de prueba: SOLO el bloque de escritorios por monitor de naranjos.lua
echo 'return { por_monitor = true }' > "$H/.config/naranjos/escritorios.lua"
{ echo 'local mainMod = "SUPER"'
  echo 'hl.config({ misc = { disable_hyprland_logo = true, disable_splash_rendering = true } })'
  sed -n '/^-- >>> escritorios-por-monitor/,/^-- <<< escritorios-por-monitor/p' "$LUA"
  echo 'ESC = escritorios'
} > "$H/prueba.lua"
grep -q 'escritorios.activa()' "$H/prueba.lua" || { echo "No encuentro el bloque escritorios-por-monitor en $LUA"; exit 2; }

arranca(){
  : > "$H/hl.log"
  env -i PATH="$PATH" HOME="$H" XDG_RUNTIME_DIR="$RUN" WAYLAND_DISPLAY="$PADRE" AQ_BACKENDS=wayland \
      Hyprland -c "$H/prueba.lua" > "$H/hl.log" 2>&1 &
  HLPID=$!
  for _ in $(seq 1 40); do
    SIG=$(ls -t "$RUN/hypr" 2>/dev/null | head -1)
    [ -n "$SIG" ] && [ -S "$RUN/hypr/$SIG/.socket.sock" ] && XDG_RUNTIME_DIR="$RUN" HYPRLAND_INSTANCE_SIGNATURE="$SIG" hyprctl monitors >/dev/null 2>&1 && return 0
    sleep 0.5
  done
  echo "Hyprland no arrancó:"; tail -5 "$H/hl.log"; exit 2
}
export_env(){ export XDG_RUNTIME_DIR="$RUN" HYPRLAND_INSTANCE_SIGNATURE="$SIG"; }
para(){ mata; sleep 1; HLPID=""; rm -rf "$RUN"/hypr "$RUN"/wayland-*; sleep 0.5; }

# --- ayudas ---------------------------------------------------------------------------------------
lua(){ local f="$H/q.lua"; printf 'local f = io.open("%s/q.out","w"); f:write(tostring(%s)); f:close()\n' "$H" "$1" > "$f"; rm -f "$H/q.out"
       hyprctl eval "dofile('$f')" >/dev/null 2>&1; for _ in 1 2 3 4 5 6 7 8 9 10; do [ -e "$H/q.out" ] && break; sleep 0.1; done; cat "$H/q.out" 2>/dev/null; }
json(){ hyprctl "$1" -j | python3 -I -c "import json,sys; d=json.load(sys.stdin); $2"; }
esc_de(){ lua "ESC.bloque(hl.get_monitor('$1'))"; }              # bloque de un monitor
ws_activo(){ json monitors "
for m in d:
    if m['name']=='$1': print(m['activeWorkspace']['id'])"; }  # escritorio que muestra un monitor
ws_en(){ json workspaces "
r='-'
for w in d:
    if w['id']==$1: r=w['monitor']
print(r)"; }                                                   # en qué monitor está un escritorio
ventanas_en(){ json clients "print(sum(1 for c in d if c['workspace']['id']==$1))"; }
ids(){ json monitors "print(' '.join('%s=%s' % (m['name'], m['id']) for m in d))"; }
foco(){ hyprctl dispatch "hl.dsp.focus({ monitor = \"$1\" })" >/dev/null; sleep 0.3; }
ir(){ foco "$1"; lua "(ESC.ir($2))" >/dev/null; sleep 0.4; }      # «Super + N» estando en el monitor $1
abre_ventana(){ local antes; antes=$(json clients "print(len(d))")
  env WAYLAND_DISPLAY="$RUN/wayland-1" XDG_RUNTIME_DIR="$RUN" $TERM_CMD >/dev/null 2>&1 &
  for _ in $(seq 1 40); do [ "$(json clients 'print(len(d))')" -gt "$antes" ] && { sleep 0.5; return 0; }; sleep 0.25; done
  echo "  (no pude abrir una ventana de prueba con $TERM_CMD)"; return 1; }
enchufa(){ hyprctl output create headless "$1" >/dev/null; sleep 1; }
desenchufa(){ hyprctl output remove "$1" >/dev/null; sleep 1; }

OK=0; MAL=0
verifica(){ # verifica "qué" esperado obtenido
  if [ "$2" = "$3" ]; then OK=$((OK+1)); printf '  \e[32m✔\e[0m %s\n' "$1"
  else MAL=$((MAL+1)); printf '  \e[31m✘\e[0m %s  (esperado «%s», salió «%s»)\n' "$1" "$2" "$3"; fi; }

# ===================================================================================================
echo "== 1. Tres monitores: el de la ventana anidada y dos virtuales =="
arranca; export_env; sleep 1
N=$(hyprctl monitors -j | python3 -I -c 'import json,sys; print(json.load(sys.stdin)[0]["name"])')
enchufa PA; enchufa PB
verifica "el monitor $N es el bloque 0"                      0  "$(esc_de $N)"
verifica "PA es el bloque 1"                                 1  "$(esc_de PA)"
verifica "PB es el bloque 2"                                 2  "$(esc_de PB)"
verifica "PA enseña su primer escritorio (11)"               11 "$(ws_activo PA)"
verifica "PB enseña su primer escritorio (21)"               21 "$(ws_activo PB)"
ir PA 3; abre_ventana; ir PB 5; abre_ventana; ir "$N" 2; abre_ventana
verifica "Super+3 en PA va al escritorio 13"                 13 "$(ws_activo PA)"
verifica "Super+5 en PB va al escritorio 25"                 25 "$(ws_activo PB)"
verifica "Super+2 en $N va al escritorio 2"                  2  "$(ws_activo $N)"
echo "   numeración de Hyprland antes de desenchufar: $(ids)"

echo "== 2. Se desenchufa PA (el del medio): PB NO debe cambiar de escritorios =="
desenchufa PA
echo "   numeración de Hyprland tras desenchufar:    $(ids)   <- PB ha cambiado de número, de ahí el fallo antiguo"
verifica "PB sigue siendo el bloque 2"                       2  "$(esc_de PB)"
ir PB 1
verifica "Super+1 en PB va al 21 (con el reparto antiguo iría al 11)" 21 "$(ws_activo PB)"
verifica "los escritorios de PA no se pierden: el 13 sigue existiendo con su ventana" 1 "$(ventanas_en 13)"
verifica "el 13 ha pasado a otro monitor (no se queda en PA)" "no" "$([ "$(ws_en 13)" = PA ] && echo si || echo no)"
verifica "la ventana de PB sigue en el 25"                   1  "$(ventanas_en 25)"

echo "== 3. Se vuelve a enchufar PA: recupera SU bloque y SUS escritorios =="
enchufa PA
verifica "PA vuelve a ser el bloque 1"                       1  "$(esc_de PA)"
verifica "el escritorio 13 ha vuelto a PA"                   PA "$(ws_en 13)"
verifica "PA enseña otra vez el 13 (el último que tenía)"    13 "$(ws_activo PA)"
verifica "la ventana sigue en el 13"                         1  "$(ventanas_en 13)"
verifica "PB conserva el 21-30 (25 sigue en PB)"             PB "$(ws_en 25)"

echo "== 4. Se enchufan en otro orden: sigue mandando la identidad, no el orden =="
desenchufa PB; desenchufa PA
enchufa PB; enchufa PA
verifica "PB sigue siendo el bloque 2"                       2  "$(esc_de PB)"
verifica "PA sigue siendo el bloque 1"                       1  "$(esc_de PA)"
verifica "el escritorio 25 está en PB"                       PB "$(ws_en 25)"
verifica "el escritorio 13 está en PA"                       PA "$(ws_en 13)"

echo "== 5. Se cierra la sesión y se vuelve a abrir con los monitores en otro orden =="
echo "   fichero de bloques:"; sed 's/^/     /' "$H/.config/naranjos/escritorios-monitores.tsv" 2>/dev/null
para; arranca; export_env; sleep 1
enchufa PB; enchufa PA      # ahora PB se enchufa antes que PA
N2=$(hyprctl monitors -j | python3 -I -c 'import json,sys; print(json.load(sys.stdin)[0]["name"])')
verifica "tras reiniciar, PB sigue siendo el bloque 2"       2  "$(esc_de PB)"
verifica "tras reiniciar, PA sigue siendo el bloque 1"       1  "$(esc_de PA)"
verifica "tras reiniciar, $N2 sigue siendo el bloque 0"      0  "$(esc_de $N2)"

echo "== 6. Un monitor nuevo recibe el primer bloque libre y no pisa los demás =="
enchufa PC
verifica "PC es el bloque 3"                                 3  "$(esc_de PC)"
verifica "PC enseña el 31"                                   31 "$(ws_activo PC)"

echo "== 7. Recargar la configuración (hyprctl reload) no revuelve nada =="
hyprctl reload >/dev/null 2>&1; sleep 1.5
verifica "tras recargar, PA sigue siendo el bloque 1"        1  "$(esc_de PA)"
verifica "tras recargar, PB sigue siendo el bloque 2"        2  "$(esc_de PB)"
verifica "tras recargar, PC sigue siendo el bloque 3"        3  "$(esc_de PC)"

echo "== 8. Cómo se reconoce un monitor real (modelo y serie, no el conector) =="
id(){ lua "ESC.identidad_base($1)"; }
verifica "el mismo monitor en DP-1 y en DP-3 es el mismo" \
  "$(id '{ name = "DP-1", description = "Dell Inc. DELL U2720Q ABC123 (DP-1)", serial = "ABC123" }')" \
  "$(id '{ name = "DP-3", description = "Dell Inc. DELL U2720Q ABC123 (DP-3)", serial = "ABC123" }')"
verifica "la identidad es el modelo con su serie, sin el conector" \
  "desc:Dell Inc. DELL U2720Q ABC123" "$(id '{ name = "DP-1", description = "Dell Inc. DELL U2720Q ABC123 (DP-1)", serial = "ABC123" }')"
verifica "si la descripción no trae la serie, se le añade" \
  "desc:LG Electronics 27GL S9" "$(id '{ name = "HDMI-A-1", description = "LG Electronics 27GL (HDMI-A-1)", serial = "S9" }')"
verifica "dos modelos iguales con series distintas son monitores distintos" "si" \
  "$([ "$(id '{ name = "DP-1", description = "LG 27GL (DP-1)", serial = "A1" }')" != "$(id '{ name = "DP-1", description = "LG 27GL (DP-1)", serial = "B2" }')" ] && echo si || echo no)"
verifica "sin datos de la pantalla (virtual), manda el nombre del conector" \
  "name:PA" "$(id '{ name = "PA", description = "", serial = "" }')"

echo
if [ $MAL -eq 0 ]; then printf '\e[1;32mTodo bien: %d comprobaciones.\e[0m\n' $OK; exit 0
else printf '\e[1;31m%d comprobaciones fallaron (y %d bien).\e[0m  Registro de Hyprland: %s\n' $MAL $OK "$H/hl.log"; trap - EXIT; mata; exit 1; fi
