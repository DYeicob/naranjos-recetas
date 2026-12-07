# Manual de NaranjOS 0.1 «Semilla»

Bienvenido a NaranjOS. Este manual se abre con `naranjos-ayuda` o con **Super + H**; en la web hay una versión en PDF para leer o imprimir.
Para moverte por él en la terminal: flechas o espacio para avanzar, `/` para buscar y `q` para salir.

## 1. Qué es NaranjOS

NaranjOS es una distribución de Linux construida desde cero, paquete a paquete, a partir de *Linux From Scratch* 13.1 (con systemd). No es un clon de otra distribución: cada programa se compila y se empaqueta en casa, y el código de todo está publicado.

Lo que la hace distinta:

- **Un escritorio completo y coherente.** Hyprland (ventanas en mosaico), una barra, un lanzador, avisos, bloqueo y un dock, todos con los mismos colores: oscuro y naranja, en siete temas cítricos (naranja, limón, lima, pomelo, sanguina, azahar y brisa), cada uno en versión oscura y clara.
- **Una sola orden para gestionarlo todo:** `naranjos`. Y un gestor de paquetes propio, **zumo**, que instala desde el repositorio de NaranjOS, desde Flathub o desde un fichero que te hayas bajado.
- **Seguridad de serie** (NaranjOS peel): cortafuegos, antivirus, protección de USB, DNS cifrado, VPN con *kill switch*, disco cifrado y Secure Boot.
- **Vuelta atrás:** antes de cada actualización se hace una «foto» del sistema; si algo sale mal, se arranca desde la foto.
- **17 idiomas.** El sistema, el instalador y las órdenes están traducidos; este manual está en español e inglés.
- **Sin cuentas ni dinero.** Nada de lo que trae pide registro ni pago, y nada de lo tuyo sale de tu equipo.

> **Estado.** NaranjOS 0.1 es la primera versión pública y se ofrece sin garantía. Lo que funciona y lo que aún no se ha probado está en la página «Estado» de la web.

### Cómo leer este manual

Las órdenes de terminal van en este formato: `zumo busca firefox`. Los atajos de teclado, así: **Super + Enter**. La tecla **Super** es la de Windows (en un Mac, Cmd). Si dudas, **Super + K** muestra todos los atajos y `naranjos ayuda` todas las órdenes.

## 2. Instalar NaranjOS

> **Cuidado:** instalar un sistema operativo puede borrar datos. El instalador te avisa antes de tocar nada y te pide escribir `SI`, pero haz antes una copia de lo importante.

### 2.1 Lo que necesitas

- Un PC **x86_64 con UEFI** (no sirven los equipos con BIOS antigua, ni ARM, ni Apple Silicon).
- Un **USB de 4 GB o más** (se borra entero).
- **25 GB libres como mínimo** en el disco donde vayas a instalar.
- Internet, para actualizar y para instalar aplicaciones.
- Secure Boot puede quedarse activado: NaranjOS arranca con él.

### 2.2 Descargar y comprobar la imagen

En la página de versiones (*Releases*) de https://github.com/DYeicob/naranjos-recetas baja, de la versión marcada como **Latest**:

| Fichero | Para qué sirve |
|---|---|
| `naranjos-0.1-x86_64.iso` | La imagen del sistema (unos 1,8 GB) |
| `naranjos-0.1-x86_64.iso.sha256` | Su suma de comprobación |
| `naranjos-0.1-x86_64.iso.sha256.asc` | La firma de esa suma |
| `naranjos-0.1-x86_64.paquetes.tsv` | La lista de paquetes con su licencia (opcional) |

En la carpeta donde los guardaste, comprueba que la descarga no está dañada:

    sha256sum -c naranjos-0.1-x86_64.iso.sha256

Debe decir `OK`. Después, comprueba que la suma está firmada por NaranjOS:

    curl -fsSLO https://raw.githubusercontent.com/DYeicob/naranjos-recetas/main/claves/naranjos-packager.asc
    gpg --import naranjos-packager.asc
    gpg --verify naranjos-0.1-x86_64.iso.sha256.asc

La huella de la clave de NaranjOS es `24D2 0F18 D4A5 1E6B 5222 A5A2 FCCC 1B88 ED99 63AD`. Si es otra, o la comprobación falla, **no uses esa imagen**.

### 2.3 Grabar el USB

Elige bien el dispositivo: se borra por completo.

- **Linux:** identifica el USB con `lsblk` y graba la imagen con la orden de debajo (cambia `sdX` por tu USB, sin número).
- **Windows:** Rufus (https://rufus.ie) en **modo DD**.

```
sudo dd if=naranjos-0.1-x86_64.iso of=/dev/sdX bs=4M status=progress conv=fsync
```

### 2.4 Arrancar y probar

Arranca el PC desde el USB (suele ser F12, F9, F11 o Esc nada más encender) y elige **«Probar NaranjOS»**. Es una sesión en vivo: funciona en la memoria y **no se guarda nada**. Sirve para comprobar que tu teclado, tu WiFi y tu pantalla funcionan antes de instalar.

### 2.5 Instalar

En la sesión en vivo pulsa **Super + Espacio** y elige **«Instalar NaranjOS»**.

- Se puede instalar en **el disco entero** o en **el espacio libre** de un disco, junto a Windows u otro Linux.
- El sistema queda **cifrado** (LUKS2) y en **Btrfs**, que es lo que permite las fotos del sistema.
- El instalador está en 17 idiomas y te avisa antes de borrar nada: hay que escribir `SI`.
- Con Secure Boot, el instalador crea una **clave propia de tu equipo** (MOK). Puede que en el primer arranque el equipo te pida confirmarla: sigue las indicaciones de la pantalla.
- Copiar el sistema al disco tarda unos minutos (en una máquina virtual de pruebas, menos de dos).

### 2.6 Si ya tienes Windows u otro Linux

- **Windows con BitLocker** (viene activado en muchos portátiles con Windows 11): guarda antes tu clave de recuperación en https://aka.ms/myrecoverykey. NaranjOS no toca ese disco, pero al cambiar el arranque Windows puede pedirte la clave la primera vez que lo inicies.
- **Hacer sitio:** reduce el volumen desde Windows («Administración de discos»). Linux no puede reducir un disco con BitLocker.
- **El menú de arranque** de NaranjOS enseña NaranjOS, Windows y Ubuntu si los encuentra, estén en el disco que estén. Otras distribuciones (Debian, Fedora…) no salen en ese menú: arráncalas desde el menú de arranque de tu equipo (F12, F11 o Esc).

## 3. Primeros pasos

1. En la pantalla de inicio de sesión escribe tu usuario y tu contraseña. (Si no apareciera, entra en la consola y escribe `start-hyprland`.)
2. Se abre el escritorio.
3. **Super + Enter** abre una terminal; **Super + Espacio** abre el menú de NaranjOS (escribe para buscar aplicaciones y ajustes).
4. Conéctate a internet: pulsa el icono de red de la barra y elige tu WiFi (apartado 12).
5. Actualiza el sistema: `zumo actualiza`. Antes de empezar hace una foto del sistema, por si algo falla.
6. Instala lo que necesites, p. ej. `zumo instala firefox` (apartado 8).
7. Para salir: **Super + Escape** y «Cerrar sesión».

> **Un paseo de cinco minutos:** abre una terminal (Super + Enter) y escribe `naranjos`. Sale un menú con todo: apariencia, red, seguridad, fotos, aplicaciones… Es la mejor manera de curiosear.

## 4. Atajos de teclado

Se ven en cualquier momento con **Super + K**.

### 4.1 Aplicaciones y herramientas

| Atajo | Qué hace |
|---|---|
| Super + Enter | Terminal (foot) |
| Super + Espacio | Menú de NaranjOS: aplicaciones, ajustes, temas… (escribe para buscar) |
| Super + Alt + Espacio | Solo aplicaciones |
| Super + B | Navegador (Firefox) |
| Super + E | Archivos (Thunar) |
| Super + K | Lista de atajos |
| Super + H | Este manual |
| Super + Mayús + A | Apps recomendadas (e instalar otras) |
| Super + V | Historial del portapapeles |
| Super + . | Emojis |
| Super + Ctrl + O | Copiar el texto de una zona de la pantalla |
| Super + Ctrl + D | Dictar (otra vez: escribe lo dicho) |
| Super + Ctrl + R | Nuevo recordatorio |
| Super + Ctrl + Q | Leer un QR de la pantalla |
| Super + Ctrl + C | Mantener despierto (sí / no) |
| Super + Ctrl + N | Luz nocturna |
| Super + Alt + K | Atajos de tmux |

### 4.2 Ventanas

| Atajo | Qué hace |
|---|---|
| Super + W | Cerrar la ventana |
| Super + F | Pantalla completa |
| Super + Shift + F | Maximizar (deja ver la barra) |
| Super + T | Ventana flotante o en mosaico |
| Super + J | Cambiar la división (horizontal / vertical) |
| Super + P | Pseudo-mosaico |
| Super + M | Minimizar · Super + Mayús + M: traer una minimizada |
| Super + flechas | Mover el foco entre ventanas |
| Super + Shift + flechas | Mover la ventana |
| Super + clic izquierdo | Arrastrar la ventana |
| Super + clic derecho | Cambiar el tamaño |
| Super + Alt + Inicio | Guardar el tamaño de las ventanas · Super + Inicio: recuperarlo |
| Super + Mayús + Ctrl + ← → | Llevar la ventana a otra pantalla |

### 4.3 Escritorios

| Atajo | Qué hace |
|---|---|
| Super + 1 … 0 | Ir al escritorio 1 … 10 |
| Super + Shift + 1 … 0 | Mandar la ventana a otro escritorio |
| Super + rueda del ratón | Escritorio siguiente / anterior |
| Touchpad, 3 dedos ← → | Escritorio siguiente / anterior |
| Super + S | Mostrar / ocultar el cajón |
| Super + Alt + S | Guardar la ventana en el cajón |

### 4.4 Capturas y grabaciones

| Atajo | Qué hace |
|---|---|
| Impr o Super + Shift + S | Capturar una zona |
| Shift + Impr | Capturar toda la pantalla |
| Alt + Impr | Grabar una zona (otra vez: parar) |
| Alt + Mayús + Impr | Grabar toda la pantalla |
| Super + Ctrl + M | Grabar la cámara · Ctrl + Alt + M: la cámara encima de todo |

### 4.5 Menús rápidos

| Atajo | Qué hace |
|---|---|
| Super + Ctrl + W | Menú de WiFi |
| Super + Ctrl + B | Menú de Bluetooth |
| Super + Ctrl + A | Mezclador de sonido |
| Super + Ctrl + 1…5 | Paneles: red · Bluetooth · sonido · energía · avisos |
| Super + Ctrl + S | Seguridad (naranjos-peel) |
| Super + Ctrl + V | Conectar / desconectar la VPN |
| Super + Ctrl + U | Permitir un USB bloqueado |
| Super + Ctrl + I | Idioma |
| Super + Ctrl + E | Energía (cargador / batería) |
| Super + Ctrl + P | Pantalla, tamaño del texto y barra |
| Super + Ctrl + T | Cambiar de tema cítrico |
| Super + Ctrl + Mayús + T | Modo claro / oscuro |
| Super + Ctrl + Espacio | Otro fondo de pantalla |
| Super + Alt + A | Apariencia (tema y fondo con vista previa, transparencia, esquinas…) |
| Super + Ctrl + L | Disposición: mosaico → desplazable → flotante (Super + Alt + L: al revés) |
| Super + Alt + D | Dock: mostrar / ocultar |
| Super + Ctrl + Alt + E | Reloj mundial |
| Super + Mayús + B | Mostrar / ocultar la barra |

### 4.6 Avisos

| Atajo | Qué hace |
|---|---|
| Super + , | Último aviso · con Ctrl: sus acciones · con Alt: quitarlo · con Ctrl + Alt: no molestar |
| Super + Mayús + Alt + , | Ver los últimos diez avisos |

### 4.7 Sistema

| Atajo | Qué hace |
|---|---|
| Super + L | Bloquear |
| Super + Escape | Menú del sistema: bloquear, cerrar sesión, suspender, reiniciar, apagar |
| Super + Shift + Escape | Salir de Hyprland al momento |
| Super + Shift + R | Recargar el escritorio |
| Fn + teclas de brillo / volumen | Brillo, volumen y silencio (también con la pantalla bloqueada) |
| Ctrl + teclas de brillo | Luz del teclado |
| Las dos Mayús a la vez | Bloq Mayús |

## 5. El escritorio por dentro

NaranjOS usa **Hyprland**, un gestor de ventanas en mosaico: las ventanas se reparten la pantalla solas, sin solaparse. Si prefieres ventanas flotantes como en un escritorio clásico, hay un **modo escritorio** (menú → Aspecto) con dock.

| Pieza | Programa | Configuración |
|---|---|---|
| Ventanas y atajos | Hyprland | `~/.config/hypr/hyprland.lua` |
| Barra superior | Waybar | `~/.config/waybar/config.jsonc` y `style.css` |
| Aspecto de las apps GTK | GTK 3 | `~/.config/gtk-3.0/settings.ini` |
| Fondo de pantalla | hyprpaper | `~/.config/hypr/hyprpaper.conf` |
| Bloqueo | hyprlock | `~/.config/hypr/hyprlock.conf` |
| Inactividad | hypridle | `~/.config/hypr/hypridle.conf` |
| Avisos | mako | `~/.config/mako/config` |
| Lanzador | fuzzel | `~/.config/fuzzel/fuzzel.ini` |
| Terminal | foot | `~/.config/foot/foot.ini` |
| Shell | zsh | `~/.zshrc` |

La base de NaranjOS está en `/usr/share/naranjos/hypr/naranjos.lua` y se actualiza con el sistema. **No la edites**: pon tus cambios en `~/.config/hypr/hyprland.lua`, debajo de la línea `require(...)`. Lo que escribas ahí manda sobre la base.

Tus carpetas personales (Descargas, Documentos, Imágenes, Música y Vídeos) se crean solas al entrar, con el nombre de tu idioma. Están apuntadas en `~/.config/user-dirs.dirs`.

**Si rompes algo:** `naranjos-config-usuario --forzar` vuelve a poner la configuración original de NaranjOS (guarda la tuya con la extensión `.anterior`), y `naranjos-restablece barra` (o `todo`) restablece solo la barra o todo.

### Escritorios por monitor

Con varios monitores, `naranjos-escritorios separados` da a cada uno sus propios escritorios y se los queda: Super + 1…0 va a los del monitor donde estás (el primero que NaranjOS conoce usa el 1-10, el segundo el 11-20…). Cada monitor se reconoce por su modelo y número de serie, así que si lo desenchufas o los cambias de orden, ninguno pierde sus escritorios; los del monitor desenchufado pasan a otro y vuelven solos al reconectarlo. `naranjos-escritorios estado` enseña el reparto, `olvida` lo borra y `compartidos` lo deja como siempre.

### Ventanas que se acuerdan de dónde estaban

Cada aplicación se vuelve a abrir en el escritorio donde la dejaste (`naranjos-ventanas olvida` para empezar de cero).

## 6. La barra superior

De izquierda a derecha:

- **NaranjOS**: abre el menú.
- **Escritorios 1–5**: el activo sale en naranja; pulsa uno para ir a él.
- **Ventana activa**: su título.
- **Reloj**, en el centro: al pulsarlo muestra la fecha completa; con el ratón encima, el calendario.
- **Escudo**: la seguridad. Naranja = todo bien; amarillo = algo que revisar; rojo = cortafuegos apagado o VPN caída. Con la VPN conectada sale un candado. Clic derecho: conectar o desconectar la VPN.
- **Bluetooth**, **volumen** (rueda: sube o baja; clic: mezclador; clic derecho: silenciar), **red** (clic: menú de WiFi), **brillo** (rueda).
- **Batería**, **procesador** y **memoria**.
- **Botón de apagado**: el menú del sistema.

Según lo que actives, también salen: música (clic: pausa; rueda: siguiente o anterior), micrófono, idioma del teclado, novedades de NaranjOS, reloj mundial, el tiempo, el mar, el aviso de portal cautivo y las sesiones remotas.

Super + Mayús + B la oculta o la muestra. La posición, la transparencia y el tamaño se cambian en Super + Ctrl + P.

## 7. Aspecto: temas, fondos y ventanas

**Super + Alt + A** (o `naranjos apariencia`) reúne todo: tema y fondo con vista previa, modo claro u oscuro, fuente, tamaño del texto, barra, ventanas opacas, transparentes o de cristal, esquinas, animaciones y pantalla de bloqueo.

### 7.1 Temas cítricos

Hay siete: **naranja**, **limón**, **lima**, **pomelo**, **sanguina**, **azahar** y **brisa**, cada uno en oscuro y en claro. Un tema cambia a la vez los bordes de las ventanas, la barra, el lanzador, los avisos, la terminal, el bloqueo, las apps GTK, el editor Neovim, btop y el fondo.

| Orden | Qué hace |
|---|---|
| `naranjos-tema` | Tema puesto y lista |
| `naranjos-tema pon lima` | Cambia de tema |
| `naranjos-tema siguiente` | Pasa al siguiente |
| `naranjos-tema menu` | Elegirlo en un menú (Super + Ctrl + T) |
| `naranjos-tema modo claro` / `oscuro` | El mismo cítrico en claro u oscuro (Super + Ctrl + Mayús + T) |
| `naranjos-tema fondo` | Otro fondo del tema (Super + Ctrl + Espacio) |
| `naranjos-tema crea "Mi tema" 8a2be2` | Un tema tuyo a partir de un color (oscuro y claro) |
| `naranjos-tema vscode` | Los temas de NaranjOS en VS Code / VSCodium |
| `naranjos-tema flatpak` | El tema dentro de tus aplicaciones Flatpak |
| `naranjos-tema revisa` | Qué ficheros tuyos de `~/.config` no siguen el tema |

Tus temas se guardan en `~/.local/share/naranjos/temas`.

### 7.2 Fondos de pantalla

Los fondos están en `/usr/share/backgrounds/naranjos/` (siete dibujos, cada uno en la versión de cada cítrico, y uno para el bloqueo):

| Fichero | Fondo |
|---|---|
| `naranjos-01` | Pincelada (por defecto) |
| `naranjos-02` | Órbita |
| `naranjos-03` | Gajo |
| `naranjos-04` | Onda |
| `naranjos-05` | Tinta |
| `naranjos-06` | Topográfico |
| `naranjos-07` | Huerto |
| `naranjos-bloqueo` | Pantalla de bloqueo |

Se cambia con Super + Ctrl + Espacio o desde Apariencia. `naranjos-fondo` es el programa que lo pone y lo vuelve a poner si se cae; en una máquina virtual sin gráficos 3D usa por sí solo una alternativa. También hay **fondo en movimiento**: `naranjos-fondo-video activa` (se pausa solo cuando una ventana a pantalla completa lo tapa).

### 7.3 Disposición, dock y modo escritorio

- **Disposición** (Super + Ctrl + L): cada escritorio puede ir en mosaico, desplazable o flotante.
- **Modo escritorio** (menú → Aspecto): todo flotante y con dock, como un escritorio clásico.
- **Dock** (Super + Alt + D): apps fijadas, abiertas y el menú. Clic derecho en un icono para fijarlo. Super + M minimiza; Super + Mayús + M trae una ventana minimizada.
- **Barras de título** en las ventanas flotantes: `naranjos-barras`.

### 7.4 Pantalla, fuente y luz nocturna

- **Pantalla** (Super + Ctrl + P): tamaño del texto, escala de cada monitor, posición y transparencia de la barra. `naranjos-pantalla espejo` duplica la pantalla.
- **Fuente:** `naranjos-pantalla fuente "Nombre"`.
- **Luz nocturna:** Super + Ctrl + N.
- El brillo de monitores externos se controla por DDC/CI con las mismas teclas.

## 8. Instalar programas

Hay tres sitios de donde salen los programas en NaranjOS, y **zumo los junta todos en una sola orden**:

| Origen | Para qué sirve |
|---|---|
| **Repositorio de NaranjOS** | Herramientas de terminal, librerías, el sistema, programas libres compilados en casa |
| **Flathub** | Aplicaciones con ventana de todo tipo: Firefox, LibreOffice, GIMP, Spotify, Discord, Steam, VS Code… |
| **Un fichero que te has bajado** | `.deb`, `.AppImage`, `.flatpakref` o `.pkg.tar.zst` |

### 8.1 La forma fácil: `zumo instala`

    zumo instala firefox

zumo busca primero en el repositorio de NaranjOS. Si no lo tiene, lo busca en Flathub y, si hay varias opciones, te las enseña numeradas y te deja elegir:

    «vscode» no está en el repositorio de NaranjOS. Lo busco en Flathub…
    ¿Cuál instalo? (1-3, Enter = ninguno)

Puedes dar varios nombres a la vez: `zumo instala git neovim gimp`. Las aplicaciones de Flathub se instalan en tu usuario (no hace falta contraseña) y salen en el lanzador al volver a entrar en la sesión; hasta entonces se abren con `flatpak run <id>`.

Para buscar sin instalar: `zumo busca editor` (busca en NaranjOS y en Flathub). Para quitar: `zumo quita <nombre>`, que sabe si es un paquete, una app de Flathub o un AppImage.

### 8.2 Con clics: apps recomendadas

**Super + Mayús + A** (o `naranjos-apps`) abre una lista de aplicaciones recomendadas: Obsidian, LibreOffice, ONLYOFFICE, Kdenlive, OBS Studio, GIMP, Inkscape, Krita, VLC, Signal, KeePassXC, Telegram, Discord, Spotify, Steam, Lutris, Heroic, RetroArch, GNOME Boxes, VS Code, VSCodium, Wireshark, Chromium y más. Un círculo lleno (●) marca las ya instaladas; elegir una instalada la quita.

La primera entrada de la lista es **«Buscar otra aplicación…»**: escribes el nombre y zumo la busca (en NaranjOS y en Flathub) y la instala.

### 8.3 Con doble clic: ficheros que te bajas

Si te bajas un instalador de una web, no hace falta abrir la terminal:

- **Doble clic** en un `.deb`, un `.AppImage` o un `.flatpakref` abre una ventana de «Instalar aplicaciones» que lo instala con zumo.
- O abre **«Instalar aplicaciones»** desde el menú, escribe el nombre del programa (o la ruta del fichero) y listo.
- O, en la terminal: `zumo instala ~/Descargas/el-fichero.deb`.

Qué hace zumo con cada tipo de fichero:

| Fichero | Qué ocurre |
|---|---|
| `.deb` (Debian, Ubuntu) | zumo lo **convierte en un paquete de NaranjOS** y lo instala; se quita con `zumo quita`. Avisa si le faltan librerías |
| `.AppImage` | Se guarda en `~/Aplicaciones` y sale en el lanzador. Se quita con `zumo quita` |
| `.flatpakref` o `.flatpak` | Se instala con Flatpak |
| `.pkg.tar.zst` | Se instala como paquete de NaranjOS |
| `.rpm`, `.tar.gz`, `.zip` | No son instaladores directos: zumo te dice qué hacer (mirar si está en el repositorio o en Flathub, o si trae un `.deb` o un `.AppImage`) |

> **Sobre los `.deb`.** NaranjOS no es Debian: zumo extrae los ficheros del `.deb` y los empaqueta de nuevo, pero **no ejecuta sus scripts de instalación, no instala sus programas con setuid y no resuelve las dependencias por ti**. Muchos programas (VS Code, Chrome, Discord…) funcionan bien así; si alguno pide una librería que falta, zumo te la nombra y puedes buscarla con `zumo busca`. Instala `.deb` solo de fuentes de confianza: es software que no ha pasado por NaranjOS.

> **Ejemplo real: VS Code.** El `.deb` de Microsoft se instala con `zumo instala ~/Descargas/code_….deb`. Si prefieres no depender de un `.deb`, hay una versión de Flathub (`zumo instala vscode`) y otra libre sin telemetría, VSCodium. VS Code es software propietario: NaranjOS no lo incluye en su repositorio.

### 8.4 Flatpak y Flathub

Flathub ya está configurado. Si prefieres la orden de Flatpak, también funciona:

| Orden | Qué hace |
|---|---|
| `flatpak search <texto>` | Buscar aplicaciones |
| `flatpak install flathub <id>` | Instalar (p. ej. `org.mozilla.firefox`) |
| `flatpak update` | Actualizar todas |
| `flatpak uninstall <id>` | Quitar |
| `flatpak list --app` | Ver las instaladas |

Las apps de Flatpak van aisladas del resto del sistema. `naranjos-tema flatpak` les aplica el tema de NaranjOS. Para compartir pantalla (Meet, Discord…) la app te deja elegir: haz clic en la pantalla que quieras compartir (sale un marco naranja).

### 8.5 Aplicaciones que NaranjOS instala la primera vez que las abres

Algunas herramientas (gratis y sin cuenta) se descargan de Flathub al abrirlas por primera vez: `naranjos-extra pdf` (firmar y escribir en PDF con Xournal++), `naranjos-extra disco` (mapa del disco) y `naranjos-extra juegos` (RetroArch); `naranjos-contrasenas` (KeePassXC); `naranjos-apps juegos` (Steam, RetroArch, Lutris y Heroic). Las web apps (`naranjos-webapp crea "WhatsApp" https://web.whatsapp.com`) dan ventana propia a una web; también hay accesos directos a servicios (Microsoft 365, Slack…) en el menú → Utilidades.

## 9. zumo: el gestor de paquetes

**zumo** es el gestor de paquetes de NaranjOS. Por dentro usa el motor de pacman, así que es rápido y comprueba las firmas de todo lo que instala. Cada orden tiene también su nombre en inglés (`install`, `remove`, `update`…).

### 9.1 Referencia de órdenes

| Orden | Qué hace |
|---|---|
| `zumo instala <algo…>` | Instala del repositorio, de Flathub o un fichero (`install`, `i`) |
| `zumo quita <algo…>` | Desinstala (y lo que ya no haga falta) (`remove`, `rm`) |
| `zumo actualiza` | Actualiza todo el sistema y las apps de Flathub (`update`, `up`) |
| `zumo limpia` | Quita huérfanos y vacía la caché antigua (`clean`) |
| `zumo busca <texto>` | Busca en NaranjOS y en Flathub (`search`, `s`) |
| `zumo info <paquete>` | Información de un paquete |
| `zumo lista` | Paquetes instalados (`list`, `ls`) |
| `zumo archivos <paquete>` | Ficheros que instaló un paquete (`files`) |
| `zumo de <fichero>` | Qué paquete instaló un fichero (`owns`) |
| `zumo huerfanos` | Dependencias que ya nadie usa (`orphans`) |
| `zumo licencia <paquete>` | Licencia de un paquete (`license`) |
| `zumo fuentes <paquete>` | Baja su código fuente: receta, parches y original (`source`) |
| `zumo local <fichero>` | Instala un `.pkg.tar.zst` (`install-file`) |
| `zumo exprime <receta>` | Para quien crea paquetes: construye, firma y añade al repositorio (`build`) |
| `zumo ayuda` / `zumo version` | Ayuda / versión de zumo y de pacman |

### 9.2 Cómo se organiza el repositorio

El repositorio de NaranjOS se llama `naranjos-core` y está publicado en GitHub (junto a las fuentes de todo lo que lleva). Se configura en `/etc/pacman.conf`: los paquetes tienen que estar firmados con la clave de NaranjOS (`SigLevel = Required`), salvo los ficheros locales que tú mismo instales.

### 9.3 Crear tus propios paquetes

Una receta es un fichero `PKGBUILD` (el formato de makepkg). Las de NaranjOS están en https://github.com/DYeicob/naranjos-recetas. Para compilar una: clónalo en `~/naranjos-recetas` y `zumo exprime -i <receta>` (construye, firma, añade al repositorio local y la instala). El texto completo de licencia de cada paquete está en `LICENCIAS.md`.

## 10. Actualizar y volver atrás

### 10.1 Actualizar

    zumo actualiza

Actualiza el sistema entero y las apps de Flathub. Antes de empezar hace una **foto del sistema** y comprueba que quede espacio. Si cambia el kernel, el GRUB o el shim, el menú de arranque se rehace solo. `naranjos actualiza` hace lo mismo con otro aspecto. La barra avisa cuando hay novedades de NaranjOS.

### 10.2 Las fotos del sistema

Las fotos son instantáneas de Btrfs: guardan cómo estaba la raíz del sistema (con `/boot` y `/etc`) y ocupan muy poco. **No** entran `/home` (tus ficheros), los registros ni la caché de paquetes.

| Orden | Qué hace |
|---|---|
| `fotos` | Estado |
| `sudo fotos lista` | Las fotos que hay |
| `sudo fotos crea "motivo"` | Hace una foto ahora |
| `sudo fotos borra <n>` | Borra fotos |
| `sudo fotos vuelve <n>` | Vuelve a la foto n (al reiniciar; antes guarda una foto de cómo estaba) |

Se guardan las cinco últimas fotos automáticas; las que haces tú no se borran solas.

**Si una actualización rompe algo:** reinicia, abre en el menú de arranque «Fotos de NaranjOS», elige la foto anterior y arranca tal cual: no se toca nada. Si el sistema funciona bien así, `sudo fotos vuelve <n>` la convierte en el sistema de verdad.

## 11. Seguridad

### 11.1 NaranjOS peel

`naranjos-peel` es el centro de seguridad (**Super + Ctrl + S** o el escudo de la barra). De serie incluye:

- **Cortafuegos** con toda la entrada cerrada.
- **Antivirus** (ClamAV) que vigila tus descargas.
- **Detector de rootkits** diario y comprobación de integridad del sistema.
- **Protección USB**: lo desconocido no funciona hasta que lo permites con **Super + Ctrl + U**; NaranjOS lo recuerda.
- **DNS cifrado** (Cloudflare, con Quad9 de reserva), **MAC aleatoria** en la WiFi y **kernel endurecido**.
- **AppArmor** y avisos de seguridad.

| Orden | Qué hace |
|---|---|
| `naranjos-peel` | Estado de todo |
| `naranjos-peel abre 22/tcp` | Abrir un puerto de entrada |
| `naranjos-peel cierra 22/tcp` | Cerrarlo |
| `naranjos-peel portal` | WiFi de hotel o tren con página de acceso (`portal fin` al acabar) |
| `naranjos-peel antivirus` | Estado del antivirus (`analiza`, `cuarentena`…) |
| `naranjos-peel auditoria` | Auditoría completa con Lynis |

Guía completa: `less /usr/share/doc/naranjos/peel.md`. Si el antivirus señala algo que sabes que es seguro: `naranjos-peel antivirus cuarentena` (lista), `… restaura <nombre>`, `… vacia`.

### 11.2 VPN gratis, con kill switch

NaranjOS trae su propia VPN sobre WireGuard, con **kill switch**: mientras está conectada, si el túnel se cae no sale nada a Internet. Para tenerla gratis con Proton VPN (0 €, sin tarjeta):

1. Crea una cuenta gratuita en https://account.protonvpn.com
2. Downloads → WireGuard configuration → plataforma «GNU/Linux» → un servidor gratuito → Create, y descarga el `.conf`.
3. `naranjos-peel vpn importa ~/Descargas/<fichero>.conf proton`
4. **Super + Ctrl + V** (o `naranjos-peel vpn conecta`) conecta y desconecta.

Sirve cualquier fichero de WireGuard (de otro proveedor o de tu router). `naranjos-peel vpn arranque si` la conecta sola al encender.

### 11.3 Contraseñas, llaves y huella

- **Contraseñas:** `naranjos-contrasenas` abre KeePassXC (una base cifrada en tu disco, sin cuentas; la primera vez lo instala).
- **Llave de seguridad FIDO2:** `naranjos-llave registra` y `sudo naranjos-llave activa` para usarla en `sudo` y en el bloqueo.
- **Huella dactilar** (si tu equipo tiene lector): `naranjos-huella guarda` y `sudo naranjos-huella activa`.
- **Tailscale:** `naranjos-tailscale activa` une tus equipos en una red privada (gratis).

### 11.4 Disco cifrado y Secure Boot

El sistema instalado va cifrado con LUKS2: la contraseña del disco se pide al arrancar. Con Secure Boot, el arranque de NaranjOS pasa por el *shim* firmado por Microsoft y por tu propia clave (MOK), y el kernel va firmado: un kernel sin firmar no arranca. Más en el apartado 18.

### 11.5 El kit de ciberseguridad

`naranjos-ciber` lista las herramientas para aprender y auditar que hay en tu equipo: nmap, tcpdump, John the Ripper, Hydra, aircrack-ng, gobuster, ffuf y sqlmap (Wireshark, gráfico, se instala desde las apps recomendadas); Lynis lo usa la auditoría de peel. **Úsalo solo en tus propios equipos o con permiso expreso: es la ley.**

## 12. Red, WiFi y Bluetooth

- **WiFi:** el icono de red de la barra (o Super + Ctrl + W) abre el menú de WiFi: elige la red con las flechas y pulsa Enter.
- **Bluetooth:** Super + Ctrl + B (o el icono de la barra).
- **Redes por defecto:** NaranjOS usa iwd y systemd-networkd. Si prefieres NetworkManager: `sudo naranjos-red usa networkmanager` (trae tus WiFi guardadas; si en 40 s no hay conexión, vuelve solo a iwd). Para volver: `sudo naranjos-red usa iwd`.
- **Panel de red** (`naranjos red`): WiFi cercanas, estado, ping, test de velocidad, tráfico en directo, DNS (Cloudflare, Quad9, Google, Mullvad), compartir tu WiFi por QR, banda de 2,4 o 5 GHz, WiFi de empresa y portal cautivo (con aviso en la barra).
- **WiFi con página de acceso** (hotel, tren…): `naranjos-peel portal`.
- **Test de velocidad** de la red o del disco: `naranjos velocidad`.

En todos los menús te mueves con las flechas, **Enter** elige y **q** o **Esc** cierra; **?** muestra su ayuda.

## 13. Sonido, energía e inactividad

### 13.1 Sonido

Lo gestiona **PipeWire**. Las teclas de volumen funcionan siempre, también con la pantalla bloqueada. Super + Ctrl + A abre el mezclador. Desde la terminal: `wpctl status` muestra los dispositivos y `wpctl set-volume @DEFAULT_AUDIO_SINK@ 50%` cambia el volumen.

### 13.2 Energía

`naranjos-energia` (Super + Ctrl + E) elige un perfil distinto con el cargador y con la batería, y lo aplica solo al enchufar y desenchufar. NaranjOS comprime la memoria (zram) y, si un programa se la come toda, `systemd-oomd` lo cierra para que el sistema siga vivo.

### 13.3 Inactividad

- A los 2,5 minutos baja el brillo.
- A los 4 minutos arranca el salvapantallas (cualquier tecla lo quita).
- A los 5 minutos se bloquea la sesión.
- A los 5,5 minutos se apaga la pantalla.

Se cambia en `~/.config/hypr/hypridle.conf`. **Super + Ctrl + C** mantiene el equipo despierto.

### 13.4 Hibernar

Hibernar guarda todo en el disco y apaga del todo; al encender vuelves a donde estabas.

| Orden | Qué hace |
|---|---|
| `sudo naranjos-hibernacion activa [--tam GB]` | Crea el archivo de hibernación y lo prepara todo |
| `naranjos-hibernacion estado` | Dice si está listo y, si no, qué falta |
| `naranjos-hibernacion ahora` | Hiberna ahora |
| `sudo naranjos-hibernacion desactiva` | Lo quita |

Hace falta Btrfs (como instala NaranjOS) y espacio libre del tamaño de la memoria. **Con el equipo hibernado, no montes su disco desde otro sistema** (Ubuntu, un USB…): se estropearía. Con mucha memoria en uso (más de unos 8 GB) puede fallar; en ese caso vuelves a la sesión sin perder nada.

## 14. Idioma y escritura

### 14.1 Cambiar de idioma

NaranjOS está en 17 idiomas: español, inglés, gallego, catalán, euskera, portugués (Portugal y Brasil), francés, alemán, italiano, neerlandés, polaco, ruso, ucraniano, japonés, chino y coreano. Pulsa **Super + Ctrl + I** y elige el tuyo, o en una terminal:

| Orden | Qué hace |
|---|---|
| `naranjos-idioma` | Idioma actual y lista (★ = NaranjOS ya traducido) |
| `naranjos-idioma en` | Cambia **tu** idioma (se guarda en `~/.config/locale.conf`) |
| `naranjos-idioma --sistema en` | Cambia el del sistema: pantalla de inicio de sesión y usuarios nuevos |

El cambio se ve al cerrar sesión y volver a entrar. Las apps (Firefox, las GTK…) también cambian. Salvo el gallego, ninguna traducción ha sido revisada aún por un hablante nativo: si ves una errata, o quieres traducir NaranjOS a tu idioma, mira `/usr/share/doc/naranjos/traducir.md`. El manual y los atajos solo existen en español y en inglés.

### 14.2 Escribir en chino, japonés y coreano

`naranjos-escritura activa` (se aplica al volver a entrar) y `naranjos-escritura` para elegir método: teclado normal, chino (pinyin, y Cangjie o Zhuyin si están instalados), japonés (anthy) o coreano (hangul). **Ctrl + Espacio** cambia entre tu teclado y el último método usado.

### 14.3 Teclado

El instalador pone el teclado de tu idioma. Los idiomas con alfabeto cirílico (ruso, ucraniano) arrancan con teclado inglés de EE. UU. (la disposición cirílica se añadirá en una versión posterior).

## 15. Herramientas del día a día

- **Portapapeles** (Super + V): lo último que copiaste, textos e imágenes. Solo en tu equipo; `naranjos-portapapeles borra` lo vacía.
- **Emojis** (Super + .): busca en español o en inglés; se escribe donde estés.
- **Texto de la pantalla** (Super + Ctrl + O): señala una zona y su texto queda en el portapapeles (sin internet).
- **QR** (Super + Ctrl + Q): lee un QR de la pantalla y lo copia.
- **Dictado** (Super + Ctrl + D): habla y vuelve a pulsar; el texto se escribe solo. Todo en tu equipo (whisper.cpp).
- **Capturas:** se guardan en `~/Imágenes/Capturas` y además se copian al portapapeles. El aviso tiene «Abrir» y «Editar» (flechas, texto, difuminar).
- **Grabar la pantalla** (Alt + Impr, Alt + Mayús + Impr): se guarda en `Vídeos/Grabaciones`; el punto rojo de la barra la para. **Cámara:** Super + Ctrl + M.
- **Recordatorios** (Super + Ctrl + R): `naranjos-recuerda "llamar a Ana" a las 18:30`, `… en 20m`, `… mañana 9:00`.
- **El tiempo:** `naranjos-tiempo ciudad Ourense` y sale en la barra (Open-Meteo, gratis y sin cuenta).
- **El mar** (viento, rachas, olas, periodo y mareas): `naranjos-mar` saca la tabla; `naranjos-mar lugar` elige entre lugares de ejemplo de Galicia, `naranjos-mar añade` guarda el tuyo y `naranjos-mar web` abre una página con gráficas. Datos de Open-Meteo.com (CC BY 4.0). **Orientativo:** las mareas y corrientes son de unos 8 km y no sustituyen al parte oficial ni al almanaque náutico.
- **Reloj mundial** (Super + Ctrl + Alt + E): clic derecho en el reloj de la barra para añadir ciudades.
- **Recortar vídeo:** `naranjos-recorta video.mp4 1:20 3:05` (sin perder calidad).
- **Presentaciones:** `naranjos-diapos charla.md` convierte un Markdown (diapositivas separadas por `---`) en una presentación con los colores del tema (Ctrl + P → PDF).
- **Mantener despierto** (Super + Ctrl + C) y **luz nocturna** (Super + Ctrl + N).
- **Web apps:** `naranjos-webapp crea "WhatsApp" https://web.whatsapp.com` (ventana propia, en el menú).
- **Complementos:** `naranjos-complementos instala <url-git>` añade atajos u órdenes de otros (te enseña lo que trae antes de instalarlo).
- **Sincronizar carpetas entre equipos** sin nube ni cuentas: `naranjos-sincroniza activa` (Syncthing).
- **IA local (opcional):** `naranjos-ia instala` descarga Ollama solo en tu usuario; gratis, sin cuentas y sin que nada salga de tu equipo. NaranjOS no la trae de serie. La consola de IA baja con **Super + º**.

## 16. La terminal y programar

### 16.1 La terminal: zsh

El prompt es así:

    yeicob@naranjos ~/proyecto (main) ❯

- Entre paréntesis sale la rama de git, si estás dentro de un repositorio.
- El símbolo ❯ se pone **rojo** si el último comando falló.
- Las sugerencias en gris salen de tu historial: **flecha derecha** las acepta.
- **Flecha arriba** busca en el historial lo que ya hayas empezado a escribir.
- **Tab** abre un menú de autocompletado por el que te mueves con las flechas.

Tus alias y ajustes van en `~/.zshrc` (la base está en `/etc/zsh/zshrc`). Copiar y pegar desde la terminal: `wl-copy < fichero` y `wl-paste > fichero`.

### 16.2 Herramientas incluidas

`cd` aprende tus carpetas (zoxide) · **Ctrl + R** busca en el historial (fzf) · `ls`, `ll` y `lt` con iconos (eza) · `ver fichero` (bat) · `rg` y `fd` para buscar · y los ayudantes `comprime`, `descomprime`, `convierte`, `video-ligero`, `usb-iso` y `formatea-usb`. Para ver qué ocupa el disco: `naranjos disco`.

### 16.3 Programar

- **Editor:** `nvim` (Neovim con los colores del tema) y temas para VS Code/VSCodium (`naranjos-tema vscode`).
- **Git:** `naranjos-git` te pregunta tu nombre y correo (sin iniciar sesión en ningún sitio); `lazygit` es una interfaz de terminal.
- **Lenguajes:** `mise` instala y cambia versiones de lenguajes; también están `gcc`, `go`, `rust`, `python` y `cmake`, `meson` y `ninja`.
- **Contenedores:** Podman sin root (la orden `docker` también vale) y `lazydocker` para verlos.
- **Máquinas virtuales:** QEMU/KVM y, desde las apps recomendadas, GNOME Boxes.
- **Monitor del sistema:** `btop`.
- **tmux:** con prefijo **Ctrl + a** y los colores de NaranjOS (chuleta: Super + Alt + K).

## 17. Trabajar con otros equipos

- **SSH:** `naranjos-ssh` enseña cómo está. `sudo naranjos-ssh servidor activa` deja entrar a tu equipo **solo con clave** (nunca con contraseña). `naranjos-ssh agente activa` activa el agente de claves (escribes la frase de la clave una vez por sesión).
- **Programas de otro equipo:** `naranjos-remoto` abre aquí sus programas por SSH (waypipe).
- **Red privada entre tus equipos:** `naranjos-tailscale activa`.
- **Sincronizar carpetas:** `naranjos-sincroniza activa`.
- **Escritorio remoto:** Remmina (RDP, VNC, SSH) desde las apps recomendadas.

## 18. El arranque

### 18.1 Cómo arranca NaranjOS

La cadena de arranque es propia: firmware → *shim* (firmado por Microsoft) → GRUB de NaranjOS (firmado con tu MOK) → kernel (firmado). NaranjOS solo escribe en su carpeta `EFI/naranjos` de la partición EFI y guarda una copia de la EFI entera la primera vez.

El menú de arranque enseña los kernels de NaranjOS, las **«Fotos de NaranjOS»** (el sistema como estaba antes de cada actualización), Windows y Ubuntu si están, y un acceso al firmware. En el menú de arranque, «modo texto» enseña los mensajes si algo falla.

### 18.2 Órdenes

| Orden | Qué hace |
|---|---|
| `naranjos-arranque estado` | Cómo está todo el arranque |
| `sudo naranjos-arranque menu` | Rehace el menú de arranque |
| `sudo naranjos-arranque instala` | Instala la cadena de arranque |
| `sudo naranjos-arranque kernel` | Elige el kernel por defecto (`naranjos kernel`) |
| `sudo naranjos-inicio bonito` | Entra solo y te pide la contraseña en la pantalla de bloqueo |

zumo lo rehace solo cuando cambia un kernel, el GRUB o el shim. La pantalla de arranque lleva la naranja de NaranjOS (Plymouth).

### 18.3 Si hay otras distribuciones

Windows y Ubuntu salen en el menú; Debian, Fedora y otras no (su shim solo confía en lo firmado por Canonical): arráncalas desde el menú de arranque del equipo (F12, F11 o Esc).

## 19. Problemas frecuentes

- **No se abre nada al pulsar un atajo:** abre una terminal con Super + Enter y mira si el programa existe con `which <programa>`.
- **Aviso rojo arriba de la pantalla:** hay un error en tu `hyprland.lua`. El aviso dice la línea. Corrígela; Hyprland recarga solo al guardar (o Super + Shift + R).
- **Tras actualizar quedan pocos atajos:** Super + Shift + R recarga el escritorio.
- **Algo se rompió tras actualizar:** reinicia y arranca desde una «Foto de NaranjOS» (apartado 10).
- **Un programa instalado desde Flathub no sale en el lanzador:** cierra la sesión y vuelve a entrar. Mientras, `flatpak run <id>`.
- **Un `.deb` instalado con zumo no abre:** mira qué librería dice que falta y busca quién la trae: `zumo busca <librería>`.
- **Volver a la consola sin cerrar Hyprland:** Ctrl + Alt + **Fn** + F2 (en muchos portátiles las teclas F necesitan Fn). Para volver: Ctrl + Alt + Fn + F1.
- **No puedo apagar desde el menú:** comprueba que polkit funciona con `systemctl status polkit`.
- **No suena nada:** `wpctl status` debe mostrar tu tarjeta. Si no aparece, cierra sesión y vuelve a entrar. Comprueba también que no esté en silencio.
- **Enchufo un USB (ratón, memoria…) y no funciona:** está bloqueado por seguridad. Super + Ctrl + U lo permite; NaranjOS lo recordará.
- **Una WiFi pública no carga su página de acceso:** `naranjos-peel portal` (y luego `naranjos-peel portal fin`).
- **La pantalla de inicio de sesión no aparece o falla:** Ctrl + Alt + Fn + F2, inicia sesión ahí y desactívala con `sudo systemctl disable greetd`.
- **Un programa se cuelga:** un aviso te lo dice, con «Ver por qué».
- **El fondo no se ve (máquina virtual):** NaranjOS usa una alternativa sin 3D; si sigue sin verse, mira `~/.cache/naranjos/fondo.log`.
- **Quiero volver a la configuración de fábrica del escritorio:** `naranjos-config-usuario --forzar` (guarda lo tuyo como `.anterior`).

Si nada de esto resuelve el problema, cuéntanoslo en https://github.com/DYeicob/naranjos-recetas/issues con el modelo de tu equipo y lo que ves.

## 20. Referencia rápida

### 20.1 La orden `naranjos`

`naranjos` abre el menú; `naranjos <tema> …` llama a cada herramienta (con Tab se completan). Las principales:

| Orden | Para qué |
|---|---|
| `naranjos apariencia` · `tema` · `fondo` · `fuente` · `pantalla` | Todo el aspecto |
| `naranjos disposicion` · `dock` · `barras` · `escritorios` | Ventanas y escritorios |
| `naranjos red` · `bluetooth` · `sonido` · `energia` · `notificaciones` | Conexiones y energía |
| `naranjos captura` · `camara` · `qr` · `recorta` · `diapos` · `dictado` | Captura, vídeo y texto |
| `naranjos reloj` · `tiempo` · `mar` · `recordatorio` | Reloj, tiempo y mar |
| `naranjos apps` · `webapp` · `plugin` · `ia` | Aplicaciones y complementos |
| `naranjos ssh` · `remoto` · `sincroniza` | Otros equipos |
| `naranjos seguridad` · `huella` · `contrasenas` | Seguridad |
| `naranjos fotos` · `kernel` · `actualiza` | Sistema |
| `naranjos atajos` · `ayuda` · `version` | Ayuda |

### 20.2 Dónde están las cosas

| Qué | Dónde |
|---|---|
| Tu configuración | `~/.config/…` |
| Base de la configuración de NaranjOS (no editar) | `/usr/share/naranjos/…` |
| Temas | `/usr/share/naranjos/temas` (los tuyos: `~/.local/share/naranjos/temas`) |
| Fondos | `/usr/share/backgrounds/naranjos/` |
| Documentación | `/usr/share/doc/naranjos/` (`peel.md`, `traducir.md`, este manual) |
| Aplicaciones AppImage | `~/Aplicaciones` |
| Capturas y grabaciones | `~/Imágenes/Capturas`, `~/Vídeos/Grabaciones` |
| Registro del fondo | `~/.cache/naranjos/fondo.log` |
| Repositorio de paquetes | `/srv/zumo/naranjos-core` y GitHub |

### 20.3 Glosario

- **Super:** la tecla de Windows.
- **Hyprland:** el gestor de ventanas en mosaico del escritorio.
- **zumo:** el gestor de paquetes de NaranjOS.
- **Receta (PKGBUILD):** el fichero que dice cómo compilar y empaquetar un programa.
- **Flatpak / Flathub:** formato de aplicaciones aisladas y la tienda de donde se bajan.
- **AppImage:** una aplicación en un solo fichero que se ejecuta sin instalar.
- **Foto del sistema:** una instantánea de Btrfs para volver atrás.
- **Btrfs:** el sistema de ficheros de NaranjOS; permite las fotos.
- **LUKS2:** el cifrado del disco.
- **Secure Boot:** el arranque que solo acepta código firmado.
- **MOK:** la clave propia de tu equipo con la que se firma tu kernel.
- **Shim:** el primer programa del arranque, firmado por Microsoft.
- **Kill switch:** si la VPN se cae, se corta todo Internet en vez de salir sin protección.
- **Portal cautivo:** la página de acceso de una WiFi de hotel o tren.
- **peel:** el centro de seguridad de NaranjOS.

## 21. Licencias y ayuda

NaranjOS es software libre hecho con el software libre de otros proyectos, cada uno con su licencia. Las recetas y las herramientas de NaranjOS son GPL-3.0-or-later; el arte (logo y fondos) es CC BY-SA 4.0. La lista completa de paquetes, lo que no es libre y dónde está el código fuente de cada uno están en `LICENCIAS.md` (también en la web). NaranjOS no tiene garantía de ningún tipo.

- **Web:** https://dyeicob.github.io/naranjos-recetas/
- **Código y versiones:** https://github.com/DYeicob/naranjos-recetas
- **Errores y dudas:** https://github.com/DYeicob/naranjos-recetas/issues
- **Traducir NaranjOS:** `/usr/share/doc/naranjos/traducir.md`
