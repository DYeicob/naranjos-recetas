# NaranjOS: al iniciar sesión, si no hay Flathub, se añade en segundo plano (hace falta internet; si no hay, se reintenta la próxima vez)
if command -v flatpak >/dev/null 2>&1 && [ -z "${NARANJOS_FLATHUB_HECHO:-}" ]; then
  ( ( flatpak remotes --columns=name 2>/dev/null | grep -qx flathub \
    || timeout 60 flatpak remote-add --user --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo ) >/dev/null 2>&1 & )
  NARANJOS_FLATHUB_HECHO=1
fi
