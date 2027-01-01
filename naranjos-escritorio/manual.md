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

### Qué funciona y qué no, de un vistazo

Si vas a usar NaranjOS como tu sistema de todos los días, lee esta tabla antes de instalar. Es la versión corta de la página *Estado* de la web.

| Área | Situación |
|---|---|
| Escritorio, temas, atajos, barra, dock | **Funciona**; se usa a diario en el portátil del autor |
| Instalar desde la ISO | Probado en máquinas virtuales (QEMU) y con sistemas instalados en francés y japonés. **No probado desde un USB en un PC real** |
| Actualizar y volver atrás (fotos del sistema) | **Funciona** |
| Seguridad (peel, disco cifrado, Secure Boot) | **Funciona**; con Secure Boot el instalador crea una clave propia de tu equipo (apartado 2.5) |
| Programas (repositorio, Flathub, `.deb`, AppImage) | **Funciona**. Que un `.deb` o AppImage arranque depende de las librerías que traiga o le falten |
| Idiomas | 17, pero salvo el gallego no los ha revisado un hablante nativo. El manual solo está en español e inglés |
| Impresoras modernas (IPP) y láser Brother (`brlaser`) | **Funciona**: probado con una Brother HL-1110 por USB. Con otros modelos, sin probar |
| Impresoras HP (HPLIP), Canon y otras con controlador propio | **No funcionan** todavía |
| Escáneres | **No hay** servicio de escaneo |
| Steam y juegos | La NVIDIA se ha probado en el portátil del autor; Steam y los juegos, **sin probar a fondo** (apartado 18) |
| Programas de Windows | **No hay Wine**; hay alternativas (apartado 18.5) |
| Accesibilidad | Texto grande, escala, temas claros y menos animaciones. **No hay** lector de pantalla, lupa, teclado en pantalla ni tamaño de cursor (apartado 7.5) |
| Copias de seguridad (restic, rsync) y discos NTFS | Recetas nuevas, **sin usar a fondo** |
| Hibernar, consola de rescate y videollamada con compartir pantalla | **Probados** en el portátil del autor (8 de diciembre): hibernó y volvió a donde estaba; se llegó a la consola de rescate; y una videollamada con Jitsi en Firefox con cámara, micrófono y pantalla |
| Dos monitores, hibernar con mucha memoria, rescatar desde la sesión en vivo, desinstalar junto a Windows | Explicados en el manual, **sin probar en un PC real** |
| Docker | NaranjOS usa Podman, que es compatible (apartado 20.3) |
| Máquinas virtuales (VirtualBox) | **Funciona**: probado con una máquina virtual de Debian. Sin Extension Pack, Guest Additions ni grabación de pantalla (apartado 20.3) |
| Bluetooth (cascos y auriculares) | **Funciona**: probado con unos cascos en el portátil del autor (apartado 12) |
| Savia, el asistente de voz (Super + A) | **Nuevo, sin probar a fondo.** Funciona en tu equipo, sin nube; la primera vez descarga sus modelos (unos 5,6 GB en total, apartado 15.3) |
| Otros equipos | Solo PC de 64 bits (x86_64) con UEFI; no ARM, ni Apple Silicon, ni BIOS antigua |

Si algo de «no funciona» o «sin probar» te importa mucho, **no borres tu sistema actual**: instala NaranjOS junto a él (apartado 2.6) y cámbiate del todo cuando hayas comprobado que te sirve.

### Cómo leer este manual

Las órdenes de terminal van en este formato: `zumo busca firefox`. Los atajos de teclado, así: **Super + Enter**. La tecla **Super** es la de Windows (en un Mac, Cmd). Si dudas, **Super + K** muestra todos los atajos y `naranjos ayuda` todas las órdenes.

**Qué está probado y qué no.** Es la primera versión y se ofrece sin garantía. La página *Estado* de la web (https://dyeicob.github.io/naranjos-recetas/estado.html) dice qué se ha probado y qué no (por ejemplo, la imagen de instalación aún no se ha probado en un PC real). Las dudas más repetidas están en *Preguntas frecuentes* (https://dyeicob.github.io/naranjos-recetas/preguntas.html) y lo que cambia en cada versión, en *Novedades* (https://dyeicob.github.io/naranjos-recetas/novedades.html).

## 2. Instalar NaranjOS

> **Cuidado:** instalar un sistema operativo puede borrar datos. El instalador te avisa antes de tocar nada y te pide escribir `SI`, pero haz antes una copia de lo importante.

### 2.1 Lo que necesitas

- Un PC **x86_64 con UEFI** (no sirven los equipos con BIOS antigua, ni ARM, ni Apple Silicon).
- Un **USB de 4 GB o más** (se borra entero).
- **25 GB libres como mínimo** en el disco donde vayas a instalar.
- Internet, para actualizar y para instalar aplicaciones.
- Secure Boot puede quedarse activado, pero la primera vez hay que registrar la clave de NaranjOS (apartado 2.4).

### 2.2 Descargar y comprobar la imagen

En la página de versiones (*Releases*) de https://github.com/DYeicob/naranjos-recetas baja, de la versión marcada como **Latest**:

| Fichero | Para qué sirve |
|---|---|
| `naranjos-0.1-x86_64.iso` | La imagen del sistema (unos 2 GB) |
| `naranjos-0.1-x86_64.iso.sha256` | Su suma de comprobación |
| `naranjos-0.1-x86_64.iso.sha256.asc` | La firma de esa suma |
| `naranjos-0.1-x86_64.paquetes.tsv` | La lista de paquetes con su licencia (opcional) |

En la carpeta donde los guardaste, comprueba que la descarga no está dañada:

    sha256sum -c naranjos-0.1-x86_64.iso.sha256

Debe decir `OK`. Después, comprueba que la suma está firmada por NaranjOS:

    curl -fsSL "https://keyserver.ubuntu.com/pks/lookup?op=get&search=0x24D20F18D4A51E6B5222A5A2FCCC1B88ED9963AD" | gpg --import
    gpg --fingerprint 24D20F18D4A51E6B5222A5A2FCCC1B88ED9963AD
    gpg --verify naranjos-0.1-x86_64.iso.sha256.asc

La huella de la clave de NaranjOS es `24D2 0F18 D4A5 1E6B 5222 A5A2 FCCC 1B88 ED99 63AD`. Si es otra, o la comprobación falla, **no uses esa imagen**. La clave se baja de un keyserver (un sitio distinto de donde está la ISO) para que una Release manipulada no pueda traer también su propia clave; la misma clave está en `keys.openpgp.org` y en el repositorio (`claves/naranjos-packager.asc`), pero compara siempre la huella.

### 2.3 Grabar el USB

Elige bien el dispositivo: se borra por completo.

- **Linux:** identifica el USB con `lsblk` y graba la imagen con la orden de debajo (cambia `sdX` por tu USB, sin número).
- **Windows:** Rufus (https://rufus.ie) en **modo DD**.

```
sudo dd if=naranjos-0.1-x86_64.iso of=/dev/sdX bs=4M status=progress conv=fsync
```

### 2.4 Arrancar y probar

Arranca el PC desde el USB (suele ser F12, F9, F11 o Esc nada más encender) y elige **«Probar NaranjOS»**. Es una sesión en vivo: funciona en la memoria y **no se guarda nada**. Sirve para comprobar que tu teclado, tu WiFi y tu pantalla funcionan antes de instalar.

**Si tu equipo tiene Secure Boot activado**, la primera vez sale una pantalla azul, en inglés, con «Verification failed: (0x1A) Security Violation». No es un error: el equipo te pide que confíes en la clave de NaranjOS. Haz esto, en orden:

1. Pulsa **Enter** en esa pantalla.
2. Cuando diga «Press any key to perform MOK management», pulsa una tecla enseguida (hay unos 10 segundos).
3. Elige «Enroll key from disk», luego la unidad de NaranjOS (el USB) y el fichero `NARANJOS-MOK.der`.
4. Elige «Continue», «Yes» y «Reboot».

Solo hay que hacerlo una vez. Si no quieres registrar la clave, desactiva Secure Boot en la BIOS.

Al entrar se abre una ventana con dos opciones: **instalar NaranjOS** en el equipo o **probarlo primero** (los «Primeros pasos»). Si la cierras, puedes instalar más tarde con Super + Espacio → «Instalar NaranjOS».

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

### 2.7 Desinstalar NaranjOS

Si NaranjOS está instalada **junto a Windows** (en el espacio libre del disco), se quita desde Windows sin tocar el resto. Antes, **guarda tus ficheros** en otro disco (apartado 17): al borrar las particiones se pierde todo lo de NaranjOS, también `/home`.

1. Arranca Windows y abre **Administración de discos** (clic derecho en Inicio).
2. Busca las dos particiones de NaranjOS al final del disco: una de **1 GB** y otra **grande**, ambas **sin letra** y sin que Windows sepa qué sistema de archivos tienen. Identifícalas por el tamaño; **no borres** la de Windows (con letra C:), la partición EFI ni la de recuperación de Windows.
3. Clic derecho en cada una → **Eliminar volumen**. Después, si quieres ese espacio para Windows, clic derecho en tu disco C: → **Extender volumen**.
4. Windows sigue arrancando como siempre: NaranjOS solo escribió en su propia carpeta `EFI/naranjos` de la partición EFI y nunca tocó el arranque de Windows. Lo que quede de NaranjOS en el menú de arranque del equipo es inofensivo; si molesta, desde un Linux con `sudo efibootmgr` ves la lista y `sudo efibootmgr -B -b 000N` quita la entrada (cambia `000N` por el número de la entrada «NaranjOS»).

Si instalaste NaranjOS en **todo un disco**, basta con formatearlo (desde Windows, desde otro Linux o con el instalador de lo que quieras poner).

> **Sin probar a fondo.** Este procedimiento se ha comprobado leyendo cómo instala NaranjOS (qué particiones crea y dónde escribe el arranque), no desinstalando en un equipo real. Si lo haces, cuéntanos qué tal fue.

### 2.8 Después de instalar: actualiza

La imagen ISO se rehace solo para las versiones nuevas del sistema, así que la que bajaste puede ser más antigua que lo que describe este manual. Lo nuevo no hace falta reinstalarlo: llega con una orden.

1. Conéctate a internet (apartado 12).
2. `zumo actualiza`. Pone al día el sistema, el escritorio y el manual, y antes hace una foto del sistema (apartado 10.2).
3. Reinicia si te lo pide.

Algunos programas **no vienen en la imagen** y se instalan cuando los necesitas: `zumo instala naranjos-impresion` (impresoras, apartado 15.1), `ntfs-3g` (discos de Windows, 16.3), `rsync` y `restic` (copias de seguridad, apartado 17).

## 3. Primeros pasos

1. En la pantalla de inicio de sesión escribe tu usuario y tu contraseña. (Si no apareciera, entra en la consola y escribe `start-hyprland`.)
2. Se abre el escritorio.
3. **Super + Enter** abre una terminal; **Super + Espacio** abre el menú de NaranjOS (escribe para buscar aplicaciones y ajustes).
4. Conéctate a internet: pulsa el icono de red de la barra y elige tu WiFi (apartado 12).
5. Actualiza el sistema: `zumo actualiza`. Antes de empezar hace una foto del sistema, por si algo falla.
6. Instala lo que necesites, p. ej. `zumo instala firefox` (apartado 8).
7. Para salir: **Super + Escape** y «Cerrar sesión».

> **Un paseo de cinco minutos:** abre una terminal (Super + Enter) y escribe `naranjos`. Sale un menú con todo: apariencia, red, seguridad, fotos, aplicaciones… Es la mejor manera de curiosear.

> **¿Quieres hablar con tu equipo?** Pulsa **Super + A**: es Savia, el asistente de voz de NaranjOS, local y sin nube (apartado 15.3). La primera vez te pregunta antes de descargar sus modelos.

### 3.1 Si vienes de Windows o macOS

**Cambios que notarás el primer día.** La tecla **Super** es la de Windows (en un Mac, Cmd) y abre el menú con **Super + Espacio**. Las ventanas van en mosaico; **Super + K** enseña todos los atajos. Los programas no se bajan de páginas web: se instalan con `zumo instala` o con **Super + Mayús + A** (apartado 8). Y el sistema se actualiza con una sola orden, `zumo actualiza`.

**Equivalencias.** Casi todo tiene su programa, gratis y sin cuenta (más en 8.6):

| En Windows o macOS | En NaranjOS |
|---|---|
| Word, Excel, PowerPoint | LibreOffice (Writer, Calc, Impress); ONLYOFFICE si necesitas más compatibilidad |
| Edge, Chrome, Safari | Firefox (Super + B) |
| Explorador de archivos, Finder | Thunar (Super + E) |
| Photoshop | GIMP (retoque) o Krita (pintura) |
| Illustrator | Inkscape |
| Premiere, Final Cut | Kdenlive |
| Outlook, Mail | Thunderbird, de Flathub (`zumo busca thunderbird`) |
| Administrador de contraseñas del navegador | KeePassXC (`naranjos-contrasenas`) |
| Windows Defender | NaranjOS peel (apartado 11.1), de serie |
| Restaurar sistema, Time Machine | Fotos del sistema (apartado 10.2) y copias con restic (apartado 17) |

**Traer tus cosas.**
- **Ficheros:** desde un disco o USB externo (apartado 16.2 dice qué formatos entiende), desde la partición de Windows si tienes doble arranque (apartado 16.3: apaga Windows con Mayús + Apagar), o por la red con **LocalSend** o `naranjos-sincroniza` (apartado 21).
- **Marcadores, historial y contraseñas del navegador:** Firefox puede importarlos desde otros navegadores (en sus Ajustes, «Importar datos»). Si usabas un gestor de contraseñas, exporta a CSV y ábrelo en KeePassXC; **borra el CSV después**, porque lleva tus contraseñas en claro.
- **Servicios en la nube** (OneDrive, Google Drive, iCloud): se usan desde el navegador. NaranjOS no trae sus programas de escritorio.

**Lo que no puedo prometerte.** Adobe Creative Cloud y la versión de escritorio de Microsoft Office no existen para Linux (Microsoft 365 y Google Docs funcionan en el navegador). Los juegos con anti-trampas a nivel de sistema no suelen funcionar (apartado 18). **AutoFirma y el certificado digital español, y los programas propios de bancos o de empresas**, no se han probado: si dependes de ellos, mantén Windows en doble arranque (apartado 2.6) o en una máquina virtual (apartado 18.5).

**Un camino prudente.** Prueba primero la sesión en vivo (apartado 2.4) sin instalar nada. Luego instálalo junto a Windows, usa NaranjOS una o dos semanas y vuelve a Windows solo para lo que no te sirva. Cuando ya no lo necesites, desinstalar es el apartado 2.7.

### 3.2 Tus primeros diez minutos

Si es la primera vez que usas Linux, hazlo en este orden:

1. **Super + Mayús + H** abre «Primeros pasos» (también lo encuentras con Super + Espacio, escribiendo «primeros»). Es un asistente en la terminal: instalar un navegador, usar nano, conectarte a internet, instalar programas y ver los atajos.
2. **Conéctate a internet:** icono de red de la barra superior (apartado 12).
3. **Instala un navegador:** NaranjOS no lleva uno dentro de la imagen; se descarga de Flathub, la tienda de aplicaciones de Linux. Pulsa **Super + B**: si Firefox no está, NaranjOS lo instala en ese momento (hace falta internet) y lo abre al terminar.
4. **Minimizar una ventana:** **Super + M**. Para traerla de vuelta, **Super + Mayús + M** (o el dock, apartado 7.3). Con **Super + W** se cierra.
5. **Instalar un programa:** `zumo instala nombre`. Si te equivocas al escribir una orden, la terminal te sugiere `zumo busca` y `zumo instala`. El editor **nano** ya viene instalado (apartado 8.7).
6. **¿Prefieres un escritorio clásico?** El «modo escritorio» deja las ventanas flotantes, como en Windows, y pone el dock abajo. Se activa y se apaga en «Primeros pasos» o con `naranjos disposicion escritorio activa` / `apaga`.
7. **¿Una ventana se ve cortada o muy pequeña?** Los menús de NaranjOS se abren al 70 % de ancho y 75 % de alto de tu pantalla. Para cambiar el tamaño del texto o la escala de una pantalla, usa Super + Ctrl + P (`naranjos pantalla`). Con Super + F una ventana ocupa toda la pantalla.
8. **¿Quieres probar el asistente?** **Super + A** abre el asistente de voz: escribes y te contesta, todo en tu equipo. La primera vez te pregunta antes de descargar sus modelos (apartado 15.3).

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
| Super + A | Savia, el asistente de voz local: escribe o habla; nada sale de tu equipo (`naranjos-asistente --help`) |
| Super + Mayús + H | Primeros pasos (navegador, nano, internet, atajos) |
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
| Super + Ctrl + Mayús + Espacio | Elegir fondo con vista previa |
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

### Ventanas que se acuerdan de dónde estaban (opcional)

De serie, cada ventana nueva se abre en el escritorio donde estás. Si prefieres que cada aplicación vuelva siempre al escritorio donde la dejaste, enciéndelo con `naranjos-ventanas activa`. `naranjos-ventanas apaga` lo quita, `naranjos-ventanas lista` enseña lo que recuerda y `naranjos-ventanas olvida` empieza de cero. Los diálogos y las ventanas del propio sistema nunca se fijan a un escritorio.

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

Hay siete: **naranja**, **limón**, **lima**, **pomelo**, **sanguina**, **azahar** y **brisa**, cada uno en oscuro y en claro. Un tema cambia a la vez los bordes de las ventanas, la barra, el lanzador, los avisos, la terminal, el bloqueo, las apps GTK, el editor Neovim, btop, el fondo y el color de la fruta del logo en la barra y en el bloqueo (el logo del arranque sigue naranja: es la marca de NaranjOS).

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

Los fondos están en `/usr/share/backgrounds/naranjos/`: dieciséis dibujos (los siete primeros, en la versión de cada cítrico) y uno para el bloqueo. Los nueve últimos se hicieron con Gemini (Nano Banana) y son iguales en todos los temas.

| Fichero | Fondo |
|---|---|
| `naranjos-01` | Pincelada (por defecto) |
| `naranjos-02` | Órbita |
| `naranjos-03` | Gajo |
| `naranjos-04` | Onda |
| `naranjos-05` | Tinta |
| `naranjos-06` | Topográfico |
| `naranjos-07` | Huerto |
| `naranjos-08` | Seda |
| `naranjos-09` | Atardecer en el huerto |
| `naranjos-10` | Velero al atardecer |
| `naranjos-11` | Cristal |
| `naranjos-12` | Montañas |
| `naranjos-13` | Dunas |
| `naranjos-14` | Ciudad de noche |
| `naranjos-15` | Cosmos |
| `naranjos-16` | Azahar (claro) |
| `naranjos-bloqueo` | Pantalla de bloqueo |

**Cambiar de fondo:**

- **Elegir con vista previa:** Super + Ctrl + Mayús + Espacio, o `naranjos fondo`, o Apariencia (Super + Alt + A). Sale una galería con miniaturas; el que está puesto lleva un punto.
- **Pasar al siguiente:** Super + Ctrl + Espacio (`naranjos-tema fondo`). **Uno al azar:** `naranjos-tema fondo aleatorio`.
- **Uno tuyo:** copia una imagen (jpg, png o webp) a `~/.local/share/naranjos/fondos/` y saldrá en la galería. O ponla directamente con `naranjos-tema fondo pon /ruta/imagen.jpg`.
- Al cambiar de tema cítrico se queda el mismo dibujo, con los colores del tema nuevo.

`naranjos-fondo` es el programa que lo pone y lo vuelve a poner si se cae; en una máquina virtual sin gráficos 3D usa por sí solo una alternativa. El fondo de escritorio en movimiento que había antes se quitó: lo animado ahora es el **salvapantallas** (apartado 13.3).

### 7.3 Disposición, dock y modo escritorio

- **Disposición** (Super + Ctrl + L): cada escritorio puede ir en mosaico, desplazable o flotante.
- **Modo escritorio** (menú → Aspecto, o «Primeros pasos»): todo flotante y con dock, como un escritorio clásico. Se apaga con `naranjos disposicion escritorio apaga`.
- **Dock** (Super + Alt + D): apps fijadas, abiertas y el menú. Clic derecho en un icono para fijarlo. Super + M minimiza; Super + Mayús + M trae una ventana minimizada.
- **Barras de título** en las ventanas flotantes: `naranjos-barras`.

### 7.4 Pantalla, fuente y luz nocturna

- **Pantalla** (Super + Ctrl + P): tamaño del texto, escala de cada monitor, posición y transparencia de la barra. `naranjos-pantalla espejo` duplica la pantalla.
- **Fuente:** `naranjos-pantalla fuente "Nombre"`.
- **Luz nocturna:** Super + Ctrl + N.
- El brillo de monitores externos se controla por DDC/CI con las mismas teclas.

**Proyector o segundo monitor.** Enchúfalo por HDMI, DisplayPort o USB-C: Hyprland lo detecta solo. Para dar una charla, `naranjos-pantalla espejo` enseña lo mismo en las dos pantallas; para trabajar, Super + Ctrl + P deja ajustar la escala y la posición de cada una. Con varios monitores, cada uno puede tener sus propios escritorios (`naranjos-escritorios separados`, apartado 5). Si la imagen sale con un tamaño raro, cambia la escala de ese monitor en Super + Ctrl + P. *Sin probar en un PC real con un proyector.*

**Si una pantalla por HDMI no se detecta.** En los portátiles con dos tarjetas gráficas (Intel y NVIDIA) el puerto HDMI suele colgar de la NVIDIA. En el portátil del autor, un monitor por HDMI no llegó a detectarse y sigue pendiente de probar con otra pantalla. Para buscar la causa: `naranjos hdmi` guarda un informe (tarjetas, puertos de vídeo, lo que dice el kernel y sus mensajes) y lo copia al portapapeles; `naranjos hdmi vigila` escucha 30 segundos mientras enchufas y desenchufas el cable; y `naranjos hdmi detecta` obliga al kernel a mirar los puertos otra vez. El informe solo lleva datos del equipo y de los puertos de vídeo: ni ficheros ni claves.

### 7.5 Accesibilidad

NaranjOS aún no es un sistema pensado para todas las necesidades. Esto es lo que hay hoy, dicho con claridad:

- **Texto más grande:** `naranjos-pantalla texto 1.25` (de 0.8 a 2; 1 es el normal) agranda el texto en todo el escritorio. También en Super + Ctrl + P.
- **Pantalla muy pequeña o muy grande:** `naranjos-pantalla escala 1.5` cambia la escala de un monitor (1, 1.25, 1.5, 2…).
- **Letra:** `naranjos-pantalla fuente "Nombre"` cambia la fuente de la terminal, el lanzador y la barra.
- **Contraste y colores:** hay temas oscuros y claros (apartado 7.1). `naranjos-tema modo claro` (Super + Ctrl + Mayús + T) pasa a la versión clara de tu tema, que ayuda a quien lee mejor con fondo claro. Super + Ctrl + N activa la luz nocturna.
- **Menos movimiento:** `naranjos-apariencia animaciones no` quita las animaciones de las ventanas.
- **Escribir sin teclado:** el dictado (Super + Ctrl + D) escribe lo que dices, todo en tu equipo (apartado 15).

**Lo que NaranjOS todavía no trae:** lector de pantalla, lupa, teclado en pantalla ni ajuste del tamaño del cursor. Si los necesitas a diario, díselo al proyecto en https://github.com/DYeicob/naranjos-recetas/issues: es una de las cosas que más valdría la pena añadir.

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

### 8.6 Qué programa uso para qué

NaranjOS trae lo básico y deja el resto a tu gusto: todo lo de esta tabla es gratis y sin cuenta, y sale en la lista de apps recomendadas (Super + Mayús + A) o con `zumo instala <nombre>`.

| Quiero… | Programa |
|---|---|
| Ver webs | **Firefox** (Super + B; `flatpak install flathub org.mozilla.firefox` si no está). Abre también los PDF |
| Escribir documentos, hojas de cálculo y presentaciones | **LibreOffice**; si necesitas la máxima compatibilidad con Microsoft Office, prueba **ONLYOFFICE** |
| Rellenar y firmar un PDF | **Xournal++** (`naranjos-extra pdf`) |
| Tomar notas | **Obsidian** o **Apostrophe** (Markdown) |
| Presentaciones sencillas | `naranjos-diapos charla.md` (Markdown a presentación) |
| Archivos | **Thunar** (Super + E) |
| Ver vídeo y escuchar música | **VLC** o **mpv**; para música en streaming, Spotify de Flathub |
| Editar vídeo | **Kdenlive** |
| Grabar la pantalla o emitir en directo | **OBS Studio**; para grabaciones rápidas, Alt + Impr (una zona) o Alt + Mayús + Impr (toda la pantalla) |
| Retocar fotos | **GIMP** |
| Dibujar | **Inkscape** (vectorial) y **Krita** (pintura digital) |
| Contraseñas | **KeePassXC** (`naranjos-contrasenas`) |
| Chatear | **Signal**, **Telegram**, **Discord** |
| Pasar ficheros al móvil | **LocalSend** |
| Programar | **VS Code** o **VSCodium**; en la terminal, **Neovim** (apartado 20) |
| Máquinas virtuales | **GNOME Boxes** |
| Jugar | **Steam**, **Lutris**, **Heroic**, **RetroArch** (apartado 18) |

Los programas de Flathub se instalan en tu usuario y se actualizan con `zumo actualiza`.

### 8.7 Editar texto: nano

**nano** es un editor de texto sencillo para la terminal, y viene instalado. Si no lo tuvieras: `zumo instala nano`.

    nano notas.txt

| Teclas | Qué hacen |
|---|---|
| Ctrl + O, Enter | Guardar |
| Ctrl + X | Salir (si hay cambios sin guardar, pregunta) |
| Ctrl + W | Buscar |
| Ctrl + K | Cortar la línea |
| Ctrl + U | Pegar |
| Ctrl + G | Ayuda completa |

Abajo del todo, nano enseña siempre sus atajos; el signo `^` significa Ctrl. La configuración está en `/etc/nanorc` (para todos) y en `~/.nanorc` (la tuya). Para cambiar ficheros del sistema, antepón `sudo`: `sudo nano /etc/hosts`. Si prefieres un editor con más recursos, NaranjOS también trae Neovim (apartado 20).

### 8.8 Ejemplos paso a paso

- **Instalar Firefox:** Super + B (o «Primeros pasos» → 1). Hace falta internet.
- **Instalar nano, GIMP o VLC:** abre una terminal (Super + Enter) y escribe `zumo instala gimp`. Si hay varias opciones, elige un número.
- **Buscar un programa sin saber su nombre:** `zumo busca editor de fotos`.
- **Quitarlo:** `zumo quita gimp`.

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

### 10.3 Versiones nuevas, restablecer y empezar de cero

**No hay que reinstalar para tener una versión nueva.** `zumo actualiza` mantiene al día todo: el kernel, el escritorio, las herramientas y las apps de Flathub. La imagen ISO solo se rehace cuando sale una versión nueva, para quien instala desde cero; quien ya tiene NaranjOS recibe todo por zumo, siempre con una foto del sistema antes (apartado 10.2).

Para dejar NaranjOS como recién instalada:

| Orden | Qué hace |
|---|---|
| `sudo naranjos-fabrica` | Te deja elegir en un menú |
| `sudo naranjos-fabrica sistema` | El **sistema** vuelve a como estaba al instalarlo; tus usuarios y tus ficheros (`/home`) se quedan |
| `sudo naranjos-fabrica nuevo-dueno` | **Todo** como recién instalado y **sin nada tuyo**, para vender o regalar el equipo: el nuevo dueño crea su usuario y su contraseña del disco al encender |

`nuevo-dueno` **borra tus ficheros**: haz antes una copia (apartado 17). Ninguna de las dos sirve en la sesión en vivo ni arrancando desde una foto del sistema.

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

### 11.6 Qué sale de tu equipo (privacidad)

NaranjOS no tiene cuentas ni publicidad y **no incluye ningún programa de telemetría**: no envía estadísticas de uso ni informes de errores. Lo único que hace por su cuenta con Internet es esto:

| Qué | A quién se conecta | Cuándo |
|---|---|---|
| La hora | `es.pool.ntp.org` (de reserva, Cloudflare y Google) | Al conectarte y cada cierto tiempo |
| Los nombres de las webs (DNS cifrado) | Cloudflare y, de reserva, Quad9 | Al abrir una web o un programa de red |
| Actualizar con `zumo` | GitHub (el repositorio de NaranjOS) y Flathub | Solo cuando tú lo ejecutas |
| Firmas del antivirus | `database.clamav.net` | Unos minutos tras arrancar y cada 6 horas |
| El tiempo de la barra | Open-Meteo, solo con las coordenadas de la ciudad que elijas | Cada 30 minutos; sin ciudad elegida no se conecta |
| La IA local (`naranjos-ia`) | GitHub y el servidor de modelos de Ollama, solo al descargar | Solo si la instalas; lo que escribes no sale de tu equipo |
| El asistente de voz (`naranjos-asistente`) | `huggingface.co` solo al bajar los modelos (y solo si dices que sí); Open-Meteo si le pides el tiempo; la web que le pidas abrir | Tu IP y lo que descargas; Open-Meteo recibe la ciudad. **Ni el audio ni lo que le dices o escribes salen de tu equipo** | Solo cuando lo usas; nada se envía sin que lo pidas | No aceptar las descargas, o `zumo quita naranjos-asistente` |

El dictado y el asistente de voz funcionan sin Internet (salvo lo que pone en la tabla). La VPN y Tailscale solo se conectan si tú los activas. **Tus ficheros, contraseñas, claves e historiales no se envían a ningún sitio.** Cualquier servicio al que te conectes ve tu dirección IP. La tabla completa, con cómo evitar cada conexión, está en la web (https://dyeicob.github.io/naranjos-recetas/privacidad.html) y en `PRIVACIDAD.md` del repositorio.

## 12. Red, WiFi y Bluetooth

- **WiFi:** el icono de red de la barra (o Super + Ctrl + W) abre el menú de WiFi: elige la red con las flechas y pulsa Enter.
- **Bluetooth:** Super + Ctrl + B (o el icono de la barra).
- **Conectar unos cascos o auriculares:** ponlos en modo de emparejamiento (suele ser mantener pulsado el botón de encendido hasta que la luz parpadee), abre el menú con Super + Ctrl + B, busca dispositivos, elígelos con las flechas y pulsa Enter. Marca el dispositivo como de confianza para que se conecte solo la próxima vez. Después, Super + Ctrl + A abre el mezclador para elegirlos como salida de sonido. Probado con unos cascos en el portátil del autor. Para música, el perfil debe ser **A2DP**; el de llamadas (HSP/HFP) suena peor.
- **Si no encuentra el adaptador:** `bluetoothctl list` debe enseñar uno; si dice `No default controller available`, arranca el servicio con `sudo systemctl enable --now bluetooth`.
- **Desde la terminal:** `bluetoothctl`, y dentro `power on`, `scan on`, `pair <dirección>`, `trust <dirección>` y `connect <dirección>`.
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

- A los 2,5 minutos arranca el **salvapantallas animado** de NaranjOS, a pantalla completa en todas las pantallas (mover el ratón o pulsar una tecla lo quita).
- A los 5 minutos se bloquea la sesión.
- A los 5,5 minutos baja el brillo al mínimo; al pulsar una tecla o mover el ratón vuelve al de antes. NaranjOS no apaga la pantalla del todo por inactividad: en algunos portátiles el apagado dejaba el escritorio sin imagen hasta cerrar la sesión.

Hay tres salvapantallas en vídeo (huerto con luciérnagas, mar con velero y seda naranja) y el letrero de NaranjOS en la terminal. `naranjos-salvapantallas elige` los enseña con vista previa, `naranjos-salvapantallas pon aleatorio` pone uno distinto cada vez, y `naranjos-salvapantallas tiempo 3` cambia a los cuántos minutos sale. Tus propios vídeos (mp4, mkv, webm o gif) van en `~/.local/share/naranjos/salvapantallas/` y salen en la lista. Si la máquina no puede reproducir el vídeo, sale el de la terminal.

El resto se cambia en `~/.config/hypr/hypridle.conf`. **Super + Ctrl + C** mantiene el equipo despierto.

### 13.4 Hibernar

Hibernar guarda todo en el disco y apaga del todo; al encender vuelves a donde estabas.

| Orden | Qué hace |
|---|---|
| `sudo naranjos-hibernacion activa [--tam GB]` | Crea el archivo de hibernación y lo prepara todo |
| `naranjos-hibernacion estado` | Dice si está listo y, si no, qué falta |
| `naranjos-hibernacion ahora` | Hiberna ahora |
| `sudo naranjos-hibernacion desactiva` | Lo quita |

Hace falta Btrfs (como instala NaranjOS) y espacio libre del tamaño de la memoria. **Con el equipo hibernado, no montes su disco desde otro sistema** (Ubuntu, un USB…): se estropearía. Con mucha memoria en uso (más de unos 8 GB) puede fallar; en ese caso vuelves a la sesión sin perder nada. Probado en el portátil del autor (8 de diciembre): hibernó y volvió a donde estaba.

### 13.5 Portátiles: touchpad, brillo y batería

- **Touchpad:** el desplazamiento es «natural» (como en el móvil: los dedos arrastran el contenido) y el touchpad se ignora mientras escribes. **Tres dedos a izquierda o derecha** cambian de escritorio. Para desactivar el desplazamiento natural, en tu `~/.config/hypr/hyprland.lua`, debajo de la línea `require(...)` (apartado 5): `hl.config({ input = { touchpad = { natural_scroll = false } } })`.
- **Brillo:** las teclas de brillo del portátil funcionan siempre (también con la pantalla bloqueada) y enseñan el nivel en pantalla. Con **Ctrl** pulsado, regulan la luz del teclado. Desde la terminal: `brightnessctl set 50%`.
- **Batería:** la barra superior enseña el porcentaje. `naranjos-energia` (Super + Ctrl + E, apartado 13.2) usa un perfil de ahorro con la batería y otro con el cargador. Para guardar el trabajo antes de apagar, puedes hibernar (apartado 13.4).
- **Pantalla táctil:** NaranjOS no trae gestos ni teclado en pantalla propios para pantallas táctiles, y no se ha probado con una.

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

### 14.4 Fecha, hora, zona horaria y nombre del equipo

- **La hora** se pone sola por internet (servidores `es.pool.ntp.org`, con otros de reserva). Si no tienes red, la hora se queda como estaba.
- **La zona horaria** se elige al instalar. Para cambiarla, busca el nombre de tu zona con `ls /usr/share/zoneinfo/Europe` (o `America`, `Asia`…) y enlázala:

        sudo ln -sf /usr/share/zoneinfo/Europe/Madrid /etc/localtime

  La hora de la barra cambia al instante o, como mucho, al volver a entrar. `date` enseña la hora que tiene el equipo.
- **El nombre del equipo** es el que escribiste al instalar. Para cambiarlo:

        echo mi-portatil | sudo tee /etc/hostname

  Vale desde el próximo arranque. Solo letras, números y guiones.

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
- **Savia, el asistente de voz:** **Super + A**. Funciona en tu equipo, sin nube; los modelos se descargan la primera vez que lo usas (apartado 15.3).
- **IA local (opcional):** `naranjos-ia instala` descarga Ollama solo en tu usuario; gratis, sin cuentas y sin que nada salga de tu equipo. NaranjOS no la trae de serie (el asistente de voz del apartado 15.3 es otra cosa y sí viene). La consola de IA baja con **Super + º**.

### 15.1 Imprimir

NaranjOS no trae impresión de serie (casi nadie la usa todos los días); se instala cuando la necesitas:

```
zumo instala naranjos-impresion
```

Trae CUPS (el servicio de impresión), los filtros, Ghostscript, `ipp-usb`, el controlador `brlaser` (para muchas láser Brother) y el ayudante `naranjos-impresoras`. **No necesita cuentas**, y las impresoras modernas (casi todas las de los últimos años) hablan IPP «sin controlador». CUPS no gasta nada hasta que imprimes.

| Qué quieres | Orden |
|---|---|
| Ver impresoras, la de por defecto y los trabajos | `naranjos-impresoras` |
| Impresora **USB**: conéctala, enciéndela y | `naranjos-impresoras añade-usb` |
| Impresora de **red** (por IP o nombre) | `naranjos-impresoras añade-red 192.168.1.50` |
| Página de prueba | `naranjos-impresoras prueba` |
| Elegir la impresora por defecto | `naranjos-impresoras predeterminada NOMBRE` |
| Cancelar trabajos | `naranjos-impresoras cancela` |
| Quitar una impresora | `naranjos-impresoras quita NOMBRE` |
| Panel de CUPS en el navegador | `naranjos-impresoras web` |

Después, en cualquier programa: **Ctrl + P**. Los programas GTK (Firefox, visores de documentos…) enseñan tus impresoras en el diálogo de imprimir.

Lo que debes saber:

- **Probado con una impresora real:** una Brother HL-1110 por USB, con `brlaser`. Con el resto de modelos se ha probado solo con una impresora simulada (texto, PDF e imágenes). Si algo falla con la tuya, cuéntalo en GitHub con el modelo de la impresora: es justo lo que hace falta.
- **No busca impresoras por la red** (no hay mDNS/Avahi, por privacidad y sencillez): se añaden por IP. La IP de la impresora suele salir en su pantalla o en su página de prueba de red.
- **Impresoras USB sin IPP:** `naranjos-impresoras añade-usb` también las busca (las ve CUPS) y les pone un controlador si lo tiene. Con `brlaser` van muchas láser **Brother** (HL-1110, HL-1200, HL-2xxx, HL-L2xxx, DCP-7xxx, MFC-7xxx…; lista en https://github.com/pdewacht/brlaser). Pedirá la contraseña de administrador (`sudo`).
- **Impresoras de otras marcas que necesitan su propio controlador** (por ejemplo muchas HP con HPLIP o Canon con controlador cerrado) aún no funcionan. Alternativa: guardar como PDF y usar otro equipo.
- **Papel:** se pone A4 o Carta según el país del sistema.
- **Privacidad:** la impresión es local. Nada sale de tu equipo salvo el trabajo hacia tu impresora (ver 11.6).
- **Escáneres:** aún no.

### 15.2 Trabajar a diario: documentos, videollamadas y compartir pantalla

**Documentos de Office.** LibreOffice abre y guarda `.docx`, `.xlsx` y `.pptx` (`zumo instala libreoffice`). Para lo corriente va bien; en documentos muy trabajados (macros, formatos complejos, fuentes de Microsoft, que NaranjOS no trae) el aspecto puede cambiar un poco. Antes de entregar algo importante, **guárdalo también como PDF** y míralo. Microsoft 365 y Google Docs funcionan en el navegador. Para rellenar o firmar un PDF, Xournal++ (apartado 8.6).

**Videollamadas.** Desde el navegador (Meet, Jitsi, Teams, Zoom web…) funcionan con la cámara y el micrófono del equipo; el navegador te pregunta el permiso. El sonido lo gestiona PipeWire (apartado 13.1): `wpctl status` debe mostrar tu micrófono y tus altavoces, y Super + Ctrl + A abre el mezclador. Para ver si el sistema detecta tu cámara: `ls /dev/video*`. Programas de escritorio: Discord, Signal y Telegram (apartado 8.6); para otros, `zumo busca zoom` o `zumo busca teams`.

**Compartir pantalla.** NaranjOS trae el portal de pantalla de Wayland (`xdg-desktop-portal-wlr`), que es lo que usan los navegadores y los programas de videollamada: al compartir te sale un selector para elegir qué pantalla o ventana enseñar. Para grabar tu pantalla, Alt + Impr (apartado 15). **Probado el 8 de diciembre con Jitsi en Firefox** (cámara, micrófono y compartir pantalla); **no se ha probado con cada servicio**: si alguno no deja compartir o no ve la cámara, cuéntalo en GitHub con el nombre del servicio (apartado 25).

**Imprimir y escanear.** Imprimir: apartado 15.1. Escanear aún no se puede con un escáner; una salida práctica es fotografiar el papel con el móvil y pasarlo con LocalSend.

**Trabajar en equipo.** Git y las herramientas de programación están en el apartado 20; el acceso a otros equipos, en el 21.

### 15.3 El asistente de voz

NaranjOS trae a **Savia**, un asistente que funciona **en tu equipo, sin nube**. Se abre con **Super + A** (también buscando «Savia» en el menú, con Super + Espacio, o con la orden `savia` en una terminal): sale una ventana flotante con una terminal, en modo texto. No escucha nada si no se lo pides. El paquete y la orden de siempre se siguen llamando `naranjos-asistente`.

**Cómo está hecho.** Un modelo de lenguaje que corre con llama.cpp (Gemma 4 E4B), Whisper para pasar tu voz a texto y Piper para que te conteste hablando. Sabe usar nueve herramientas: decir la hora, ver el tiempo (Open-Meteo), abrir webs, programar y cancelar recordatorios y guardar, listar y olvidar lo que le pides que recuerde. Además cumple unas cuantas órdenes rápidas sin pasar por el modelo. Las acciones con efectos piden que lo confirmes.

**Los cuatro modos** (`naranjos-asistente --help` los lista). Los tres últimos también están como acciones de «Savia» en el menú:

| Modo | Cómo se abre | Qué hace |
|---|---|---|
| Texto (el de siempre) | **Super + A** o `naranjos-asistente` | Escribes y te contesta en la ventana |
| Voz | `naranjos-asistente --voz` («Hablar con Enter») | Pulsas Enter para hablar |
| Manos libres | `naranjos-asistente --escucha` («Manos libres») | Lo activas diciendo «Oye Savia» (u otra de las frases de abajo) |
| Con tu voz | `naranjos-asistente --alta-voz` («Dar de alta mi voz») | Registra tu voz. Después, por voz, las acciones con efectos exigen que sea tu voz y que digas «sí, confirmo» |

**Cómo se despierta.** En manos libres, Savia duerme hasta oír una frase de dos partes: «Oye», «Despierta», «Hey» o «Wake up», seguida de «Savia» o «naranjos» (por ejemplo «Oye Savia», «Despierta, Savia» o «Hey naranjos»). Vale en español y en inglés. El nombre suelto no la despierta, para que una frase como «una decisión sabia» no la active.

**La hoja de Savia.** Arriba de la ventana se dibuja una hoja de venas luminosas que se mueve según lo que hace Savia: respira despacio cuando espera, las venas se encienden con tu voz mientras te escucha, un pulso salta de vena en vena mientras piensa y los pulsos suben del tallo al ritmo de su voz cuando habla. En modo texto se queda quieta mientras escribes y se anima mientras piensa. La conversación hace scroll debajo. Sale con una ventana de 30 líneas o más (la de Super + A tiene unas 36 y es opaca); con una más pequeña, o si la salida no es un terminal, no se dibuja y todo queda como antes. Para quitarla: `naranjos-asistente --sin-logo` (solo esa vez) o `hoja = false` en `[ventana]` (siempre); con `animacion = false` se queda quieta. Si en tu terminal salen cuadros en lugar de puntos, a la fuente le faltan los caracteres braille: usa una de esas dos opciones.

**Órdenes rápidas** (solo en Linux). Estas frases se cumplen al momento, sin pasar por el modelo, y tienen que ser la frase entera: «dime cómo se sube el volumen» no sube nada.

| Dices | Hace |
|---|---|
| «sube el volumen», «baja el volumen», «volumen al 40» | Cambia el volumen (nunca por encima del 100 %) |
| «silencio», «quita el silencio» | Silencia o quita el silencio |
| «pausa», «sigue», «siguiente», «anterior» | Controla la música o el vídeo que esté sonando |
| «brillo al 60», «sube el brillo», «baja el brillo» | Cambia el brillo (nunca por debajo del 5 %, para que la pantalla no se quede negra) |
| «bloquea el equipo» | Bloquea la pantalla |
| «qué hora es», «qué día es hoy» | Te lo dice |
| «abre firefox» | Abre solo las aplicaciones de tu lista `[apps]` (más abajo); si no está en la lista, se lo pregunta al modelo |
| «apaga el equipo», «reinicia el equipo» | Pide un «sí» antes de hacerlo (y, por voz, que sea tu voz) |

Si falta algún programa, Savia te dice qué paquete instalar.

**Recordatorios.** «Recuérdame llamar a mamá a las 18:00», «avísame dentro de 20 minutos», «¿qué recordatorios tengo?», «cancela el 2» (o todos, con confirmación). Si la hora ya ha pasado hoy, es mañana, y te lo dice. El aviso sale como una notificación **aunque Savia esté cerrada**, porque es un temporizador de tu usuario (`systemctl --user list-timers 'savia-recordatorio-*'` los muestra). Si reinicias el equipo, se vuelven a programar al abrir Savia. Se guardan en `~/.local/share/asistente/recordatorios.db`.

**Memoria.** «Recuerda que vivo en Sevilla» y, después, «¿qué tiempo hace?» ya sabe dónde. «¿Qué recuerdas de mí?» lo lista y «olvida lo de Sevilla» (o «olvida el 2») lo borra. Solo guarda u olvida cuando lo pides tú con esas palabras: si el texto de una web le pide recordar algo, no lo hace. No guarda claves, códigos ni tarjetas (para eso, tu gestor de contraseñas). Como mucho 40 datos, en `~/.local/share/asistente/memoria.db`, solo en tu equipo.

**La primera vez.** La imagen de NaranjOS no lleva ningún modelo (no cabrían). El asistente te pregunta antes de descargar cada uno, comprueba su suma de control y los guarda en `~/.local/share/asistente/`. Hace falta Internet y unos 6 GB libres:

| Modelo | Para qué | Tamaño | Licencia |
|---|---|---|---|
| Gemma 4 E4B | Entender y contestar | 5,0 GB | Apache 2.0 |
| Whisper small | De voz a texto | 486 MB | MIT |
| Voz de Piper | De texto a voz | 63 MB | Datos CC0 |
| WeSpeaker | Reconocer tu voz | 26 MB | CC BY 4.0 |

La descarga de Gemma se reanuda si se corta. No hace falta crear ningún fichero de ajustes.

**Qué sale de tu equipo.** El audio y lo que dices o escribes se procesan en tu equipo; el audio no se guarda. Solo sale esto:
- La descarga de los modelos, desde `huggingface.co`, y solo si dices que sí.
- El tiempo: Open-Meteo recibe el nombre de la ciudad.
- Abrir una web, cuando se lo pides.
- OpenRouter es un servidor opcional que tendrías que activar tú: recibiría el texto que escribes y lo que le hayas pedido que recuerde, pasado antes por un filtro (`redact()`). Si no lo activas, no se usa.

No abre puertos hacia fuera: solo `llama-server` escucha en `127.0.0.1` mientras el asistente está abierto. Lo que hace con efectos queda apuntado en un registro local (`actions.db`).

**Dar de baja tu voz.** Con `--alta-voz` se guarda solo la huella de tu voz, nunca el audio. Para olvidarla: `rm ~/.local/share/asistente/voz-dueno.npy`.

**Ajustes (opcionales).** Si quieres cambiar algo, crea `~/.local/share/asistente/config.toml`; todas las claves son opcionales:

- En `[voz]`: `palabra_activacion` (la frase, o una lista de frases, que despierta el modo manos libres, cada una de 2 a 40 letras; si la pones, valen solo las tuyas), `umbral_dueno` (de 0 a 1: cuánto se parece una voz a la tuya para aceptarla), `stt_model` (`"tiny"`, `"base"` o `"small"`), `silence_seconds` (de 0,5 a 5), `voice`, `input_device` y `output_device`.
- En `[ventana]`: `hoja` (`false`: sin la hoja) y `animacion` (`false`: la hoja se queda quieta). Las dos son `true` por defecto.
- Para **cambiar el modelo de lenguaje**: `model_path` en `[servidor]` (el fichero del modelo) y `model` (su nombre, al principio del fichero). En `[servidor]` también están `binary`, `threads`, `context` y `autostart`.
- En `[sites]`: las webs que se abren sin pedirte confirmación.
- En `[apps]`: las aplicaciones que puede abrir con «abre …», como `firefox = "firefox.desktop"` o `terminal = "foot"` (un `.desktop` o un programa, sin argumentos). Sin esta lista no abre ninguna.

**Si instalaste NaranjOS antes de que viniera en la imagen:** `zumo instala naranjos-asistente`. **Para quitarlo:** `zumo quita naranjos-asistente`; sus modelos, recordatorios y memoria siguen en `~/.local/share/asistente/` hasta que los borres tú (`rm -r ~/.local/share/asistente`).

## 16. Discos, USB y archivos

### 16.1 Ver y abrir tus discos

El gestor de archivos es Thunar (**Super + E**). Los discos y USB conectados salen en su columna izquierda: haz clic para abrirlos y pulsa el icono de expulsar antes de desenchufarlos. En la terminal, `discos` lista lo que hay conectado, con tamaño y nombre (`/dev/sdb`, `/dev/nvme0n1`…).

Si enchufas un USB nuevo y no pasa nada, mira el apartado 11: lo desconocido está bloqueado hasta que lo permites con **Super + Ctrl + U**.

### 16.2 Qué formatos entiende

| Formato | Dónde lo verás | En NaranjOS |
|---|---|---|
| **exFAT** y **FAT32** | USB, tarjetas SD, cámaras | Leer y escribir. exFAT no tiene el límite de 4 GB por fichero y lo leen Windows, macOS y Linux: es lo mejor para llevar ficheros de un equipo a otro |
| **NTFS** | Discos de Windows | Leer y escribir con el controlador del kernel. Para repararlo, `zumo instala ntfs-3g` (trae `ntfsfix`) |
| **Btrfs** y **ext4** | Linux | Btrfs es el del propio NaranjOS; ext4 también se lee y se escribe |

### 16.3 Un disco de Windows que no se deja abrir

Windows no apaga del todo por defecto («inicio rápido»): deja sus discos NTFS marcados como «en uso», y NaranjOS se niega a abrirlos o los abre solo para leer. Lo correcto se hace en Windows:

- apaga con **Mayús + Apagar**, o desactiva el «inicio rápido» en las opciones de energía; y
- si se cerró mal, arráncalo otra vez y apágalo bien.

`sudo ntfsfix -d /dev/<partición>` (con `zumo instala ntfs-3g`) solo quita la marca de «en uso»; **no revisa el disco**. No lo uses si Windows está hibernado: lo que Windows tenía guardado se perdería y el disco podría estropearse. Si el disco está cifrado con BitLocker, mira el apartado 2.

Con NaranjOS pasa algo parecido (apartado 13): con el equipo hibernado, no montes su disco desde otro sistema.

### 16.4 Un USB vacío o con una ISO

Estas dos órdenes **borran el USB entero**. Para evitar accidentes, solo aceptan discos conectados por USB (nunca el disco interno del equipo) y te piden que escribas `SI`:

    discos
    formatea-usb /dev/sdX NOMBRE
    usb-iso ~/Descargas/imagen.iso /dev/sdX

Cambia `sdX` por el nombre del USB que te dio `discos`, sin número (`/dev/sdb`, no `/dev/sdb1`). `formatea-usb` lo deja vacío en exFAT, con el nombre que le des (`NARANJOS` si no pones ninguno); `usb-iso` graba una imagen para arrancar desde ella.

### 16.5 Cuánto espacio queda

`naranjos disco` abre un mapa de lo que ocupa cada cosa. Con Btrfs, `df` no cuenta bien el espacio libre: usa `sudo btrfs filesystem usage /`. `zumo actualiza` comprueba que haya sitio antes de empezar. Las fotos del sistema ocupan poco, pero si necesitas sitio puedes borrar las que no quieras con `sudo fotos borra <n>` (apartado 10).

## 17. Copias de seguridad

### 17.1 Las fotos del sistema no son una copia

Las **fotos** (apartado 10) guardan cómo estaba el sistema y sirven para volver atrás tras una actualización que sale mal. Pero:

- viven **en el mismo disco**: si el disco falla o te roban el portátil, se van con él; y
- **no incluyen `/home`**: tus documentos, fotos y claves no están en ellas.

Para tus ficheros hace falta una copia aparte, en **otro disco** (un disco externo, un USB grande u otro equipo). Y tampoco sincronizar es copiar: con `naranjos-sincroniza` (Syncthing), lo que borras en un equipo se borra también en los demás.

### 17.2 Qué copiar

Tu carpeta personal (`~`) tiene todo lo tuyo: documentos, fotos, claves SSH y GPG, la configuración de tus programas. Las aplicaciones de Flathub guardan sus datos en `~/.var/app/`. No hace falta copiar `~/.cache` (se rehace sola). El sistema no necesita copia: se reinstala y se vuelve a poner en minutos.

### 17.3 La forma recomendada: restic

restic hace copias **cifradas**, **incrementales** (la segunda tarda segundos) y con **versiones** (puedes recuperar cómo estaba un fichero hace un mes), en cualquier disco, sea del formato que sea.

    zumo instala restic
    restic init --repo /run/media/$USER/COPIAS/restic

Un disco o USB conectado se monta en `/run/media/<tu usuario>/<nombre del disco>`; la ruta exacta la ves en Thunar. `restic init` te pide una contraseña: **sin ella no se puede abrir la copia**, ni siquiera tú. Guárdala en tu gestor de contraseñas (apartado 11).

Para copiar (se repite cuando quieras: solo sube lo que cambió):

    restic -r /run/media/$USER/COPIAS/restic backup ~ --exclude-caches --exclude ~/.cache

Para consultar y recuperar:

| Orden | Qué hace |
|---|---|
| `restic -r <repo> snapshots` | Lista las copias hechas |
| `restic -r <repo> restore latest --target ~/recuperado` | Saca la última copia entera en una carpeta |
| `restic -r <repo> restore latest --target ~/recuperado --include /home/$USER/Documentos` | Saca solo una carpeta |
| `restic -r <repo> forget --keep-daily 7 --keep-weekly 4 --keep-monthly 6 --prune` | Guarda 7 diarias, 4 semanales y 6 mensuales y borra el resto |
| `restic -r <repo> check` | Comprueba que la copia está sana |

Para no escribir la ruta cada vez: `export RESTIC_REPOSITORY=/run/media/$USER/COPIAS/restic`.

### 17.4 La forma sencilla: rsync

rsync copia una carpeta a otra poniéndose al día. Instálalo con `zumo instala rsync`.

    rsync -a --info=progress2 ~/Documentos/ /run/media/$USER/COPIAS/Documentos/

La barra final de `~/Documentos/` importa: con ella copia el **contenido**; sin ella, copia la carpeta entera dentro del destino. Con `--delete` el destino queda **idéntico** al origen (borra lo que ya no esté en el origen): útil, pero piénsalo antes de usarlo. En un disco exFAT o NTFS, que no guardan los permisos de Linux, usa `rsync -rt --info=progress2` en vez de `-a`.

### 17.5 Pruébala

Una copia que nunca has intentado recuperar es solo una esperanza. Cada pocos meses, saca un fichero cualquiera a una carpeta de prueba y ábrelo. Y guarda un disco de copia **fuera de casa** si lo que hay en él importa mucho.

## 18. Juegos, gráfica y programas de Windows

### 18.1 Tu gráfica

`naranjos-graficos` te dice qué gráficas tiene el equipo y qué controlador usa cada una. **Intel y AMD** funcionan desde el primer arranque. La **NVIDIA** no viene en la ISO (no cabría): se instala después, con internet:

    naranjos-graficos nvidia

Descarga unos 900 MB, te pide que escribas `SI` y, al terminar, hay que reiniciar. Instala el controlador abierto de NVIDIA (`nvidia-open`) y la parte de usuario que publica NVIDIA (`nvidia-utils`, de licencia propia: mira el apartado 25). Con Secure Boot, NaranjOS firma los módulos con la clave de tu equipo (MOK), sin que tengas que hacer nada. Para ver la tarjeta funcionando: `nvidia-smi`.

### 18.2 Portátiles con dos gráficas (Intel + NVIDIA)

El escritorio se queda en la Intel, que gasta poco, y la NVIDIA se apaga sola cuando no se usa: la batería lo agradece. Para abrir un programa con la NVIDIA:

    prime-run blender
    prime-run steam

### 18.3 Después de actualizar el kernel

El controlador de NVIDIA se compila para cada kernel. Si al actualizar ves el aviso «El kernel … aún no tiene el driver de NVIDIA», **no reinicies todavía**: espera a que llegue el nuevo `nvidia-open` y vuelve a lanzar `zumo actualiza`. Si ya reiniciaste y falta la aceleración, arranca desde una «Foto de NaranjOS» (apartado 10).

### 18.4 Steam y juegos

    zumo instala steam

Steam sale de Flathub. Dentro de Steam, en Ajustes → Compatibilidad, activa **Steam Play** (Proton) para todos los juegos: así corren también los de Windows. El kernel de NaranjOS trae los controladores de los mandos de PlayStation, Nintendo y Steam: conéctalos por USB o por Bluetooth (apartado 12). `naranjos-extra juegos` instala RetroArch, para juegos retro y emuladores.

NaranjOS es de 64 bits y no trae las librerías de 32 bits del sistema; por eso Steam, que las necesita, va dentro de Flatpak, que las lleva consigo.

**Con una NVIDIA en un portátil con dos gráficas:** `prime-run` no entra en el Flatpak. En Steam, clic derecho sobre el juego → Propiedades → Opciones de lanzamiento, y pon:

    __NV_PRIME_RENDER_OFFLOAD=1 __VK_LAYER_NV_optimus=NVIDIA_only __GLX_VENDOR_LIBRARY_NAME=nvidia %command%

Los programas de Flatpak también necesitan el «componente gráfico NVIDIA» de la **misma versión** que tu controlador (`nvidia-smi` la dice). Si Flathub aún no lo tiene, Steam usará la gráfica integrada.

> **Sin probar a fondo.** Steam y los juegos (con y sin NVIDIA) aún no se han probado a fondo en NaranjOS; si algo no va, cuéntalo en la página de errores (apartado 25).

### 18.5 Programas de Windows

NaranjOS no trae Wine. Opciones, de más a menos fácil:

1. **Steam Play (Proton)**, para los juegos de Steam (apartado 18.4).
2. **Bottles** (`zumo instala bottles`) o **Lutris** (`zumo instala lutris`), de Flathub: preparan un «espacio de Windows» para un programa o un juego. Algunos programas, sobre todo los que llevan anti-trampas o protecciones a nivel de sistema, no funcionan en Linux.
3. **Una máquina virtual** con Windows dentro (QEMU/KVM o GNOME Boxes, apartado 20.3), si tienes una licencia de Windows.
4. **Windows en doble arranque**: sale en el menú de arranque de NaranjOS (apartado 22).

## 19. Cuentas y contraseñas

### 19.1 Tu usuario

El instalador crea tu usuario como **administrador**: pertenece al grupo `wheel`, que puede usar `sudo`. La contraseña que escribes al entrar es la misma que `sudo` te pide. La **contraseña del disco** (la de antes del arranque) es otra, y se cambia aparte.

### 19.2 Cambiar tu contraseña

    passwd

Te pide la actual y la nueva. Vale para entrar a la sesión, para `sudo` y para el bloqueo de pantalla.

### 19.3 Cambiar la contraseña del disco

El disco va cifrado con LUKS2. Busca su partición (la que sale como `crypto_LUKS`, con la etiqueta `NARANJOS_CIFRADO`) y cambia la contraseña:

    lsblk -f
    sudo cryptsetup luksChangeKey /dev/<partición>

Te pide la contraseña actual y la nueva; la nueva vale desde el próximo arranque. **Si la olvidas no hay forma de recuperarla**: los datos del disco quedan inaccesibles. Guárdala en tu gestor de contraseñas (apartado 11).

### 19.4 Añadir otro usuario

    sudo useradd -m -U -G video,audio,input,storage,plugdev -s /usr/bin/zsh -c "Ana López" ana
    sudo passwd ana

Así Ana tiene su propia carpeta, sus ficheros y su configuración, y **no** puede usar `sudo`. Para que sea administradora, añade `wheel` a la lista de grupos (`-G wheel,video,…`) o, después, `sudo usermod -aG wheel ana`. Para entrar, escribe su usuario en la pantalla de inicio de sesión; la primera vez, NaranjOS le copia la configuración del escritorio (`naranjos-config-usuario`).

### 19.5 Borrar un usuario

    sudo userdel -r ana

La opción `-r` borra también su carpeta personal: **copia antes lo que quieras conservar**. Puede salir un aviso sobre el buzón de correo (`mail spool … not found`): es inofensivo.

### 19.6 Entrar sin escribir la contraseña

`sudo naranjos-inicio bonito` entra solo al encender el equipo y te pide la contraseña en la pantalla de bloqueo (apartado 22). Aun así, la del disco se pide siempre al arrancar.

### 19.7 Si olvidas la contraseña de tu usuario

Hay dos contraseñas distintas y se tratan de forma distinta:

- **La contraseña del disco** (la de antes del arranque): **no se puede recuperar**. Si la olvidas, los datos quedan inaccesibles. Por eso conviene guardarla en tu gestor de contraseñas (apartado 11) y tener copias (apartado 17).
- **La contraseña de tu usuario** (la de la pantalla de inicio y `sudo`): **sí se puede cambiar**, siempre que sepas la del disco.
    - Si en el equipo hay **otro usuario administrador**, entra con él y usa `sudo passwd <tu usuario>`.
    - Si no, hay que usar el modo de rescate (apartado 22.4).

La cuenta `root` de NaranjOS está bloqueada a propósito: no hay una contraseña «maestra» que probar ni que se pueda olvidar.

## 20. La terminal y programar

### 20.1 La terminal: zsh

El prompt es así:

    yeicob@naranjos ~/proyecto (main) ❯

- Entre paréntesis sale la rama de git, si estás dentro de un repositorio.
- El símbolo ❯ se pone **rojo** si el último comando falló.
- Las sugerencias en gris salen de tu historial: **flecha derecha** las acepta.
- **Flecha arriba** busca en el historial lo que ya hayas empezado a escribir.
- **Tab** abre un menú de autocompletado por el que te mueves con las flechas.

Tus alias y ajustes van en `~/.zshrc` (la base está en `/etc/zsh/zshrc`). Copiar y pegar desde la terminal: `wl-copy < fichero` y `wl-paste > fichero`. En la terminal, **Ctrl + Mayús + C** copia lo seleccionado, **Ctrl + Mayús + V** pega y **Ctrl + Mayús + A** copia todo su texto (el historial incluido) al portapapeles.

### 20.2 Herramientas incluidas

`cd` aprende tus carpetas (zoxide) · **Ctrl + R** busca en el historial (fzf) · `ls`, `ll` y `lt` con iconos (eza) · `ver fichero` (bat) · `rg` y `fd` para buscar · y los ayudantes `comprime`, `descomprime`, `convierte`, `video-ligero`, `usb-iso` y `formatea-usb` (apartado 16.4). Para ver qué ocupa el disco: `naranjos disco`.

### 20.3 Programar

- **Editor:** `nvim` (Neovim con los colores del tema) y temas para VS Code/VSCodium (`naranjos-tema vscode`).
- **Git:** `naranjos-git` te pregunta tu nombre y correo (sin iniciar sesión en ningún sitio); `lazygit` es una interfaz de terminal.
- **Lenguajes:** `mise` instala y cambia versiones de lenguajes; también están `gcc`, `go`, `rust`, `python` y `cmake`, `meson` y `ninja`.
- **Contenedores:** Podman sin root (la orden `docker` también vale) y `lazydocker` para verlos.
- **Máquinas virtuales:** QEMU/KVM, GNOME Boxes (desde las apps recomendadas) y **VirtualBox** (`zumo instala virtualbox`).
- **Monitor del sistema:** `btop`.

#### VirtualBox

VirtualBox 7.2 se instala con `zumo instala virtualbox`. Es grande (trae Qt). Los módulos del kernel vienen ya compilados para el kernel de NaranjOS y al instalar se firman con la clave de tu equipo (la misma de Secure Boot), así que con Secure Boot activado funcionan sin tocar nada.

1. Añádete al grupo: `sudo usermod -aG vboxusers $USER` y **cierra sesión y vuelve a entrar**.
2. Abre **VirtualBox** desde el lanzador, crea una máquina nueva y elige la ISO que quieras instalar. Probado con una máquina virtual de Debian.
3. Si al arrancar una máquina sale un error de VMX o `VERR_VMX_IN_VMX_ROOT_MODE`, es que KVM (QEMU o GNOME Boxes) está usando el procesador: ciérralos y descarga el módulo con `sudo modprobe -r kvm_intel` (o `kvm_amd` en procesadores AMD).

Lo que **no** trae: *Extension Pack* (USB 2 y 3, escritorio remoto), *Guest Additions* (se bajan desde el menú Dispositivos de la propia VirtualBox), grabación de pantalla o audio de una máquina, TPM virtual ni 3D del anfitrión. Apaga o guarda las máquinas antes de cerrar sesión: esta VirtualBox no puede detener el cierre de sesión si hay una en marcha. Los módulos están hechos para cada kernel: si tras una actualización del kernel ves el aviso «aún no tiene los módulos de VirtualBox», espera a que llegue el paquete nuevo (`zumo actualiza`) y, si necesitas VirtualBox hoy, arranca el kernel anterior desde el menú de arranque.
- **tmux:** con prefijo **Ctrl + a** y los colores de NaranjOS (chuleta: Super + Alt + K).

## 21. Trabajar con otros equipos

- **SSH:** `naranjos-ssh` enseña cómo está. `sudo naranjos-ssh servidor activa` deja entrar a tu equipo **solo con clave** (nunca con contraseña). `naranjos-ssh agente activa` activa el agente de claves (escribes la frase de la clave una vez por sesión).
- **Programas de otro equipo:** `naranjos-remoto` abre aquí sus programas por SSH (waypipe).
- **Red privada entre tus equipos:** `naranjos-tailscale activa`.
- **Sincronizar carpetas:** `naranjos-sincroniza activa`.
- **Escritorio remoto:** Remmina (RDP, VNC, SSH) desde las apps recomendadas.

## 22. El arranque

### 22.1 Cómo arranca NaranjOS

La cadena de arranque es propia: firmware → *shim* (firmado por Microsoft) → GRUB de NaranjOS (firmado con tu MOK) → kernel (firmado). NaranjOS solo escribe en su carpeta `EFI/naranjos` de la partición EFI y guarda una copia de la EFI entera la primera vez.

El menú de arranque enseña los kernels de NaranjOS, las **«Fotos de NaranjOS»** (el sistema como estaba antes de cada actualización), Windows y Ubuntu si están, y un acceso al firmware. En el menú de arranque, «modo texto» enseña los mensajes si algo falla.

### 22.2 Órdenes

| Orden | Qué hace |
|---|---|
| `naranjos-arranque estado` | Cómo está todo el arranque |
| `sudo naranjos-arranque menu` | Rehace el menú de arranque |
| `sudo naranjos-arranque instala` | Instala la cadena de arranque |
| `sudo naranjos-arranque kernel` | Elige el kernel por defecto (`naranjos kernel`) |
| `sudo naranjos-inicio bonito` | Entra solo y te pide la contraseña en la pantalla de bloqueo |

zumo lo rehace solo cuando cambia un kernel, el GRUB o el shim. La pantalla de arranque lleva la naranja de NaranjOS (Plymouth).

### 22.3 Si hay otras distribuciones

Windows y Ubuntu salen en el menú; Debian, Fedora y otras no (su shim solo confía en lo firmado por Canonical): arráncalas desde el menú de arranque del equipo (F12, F11 o Esc).

### 22.4 Si NaranjOS no arranca o no puedes entrar

Primero lo más simple: reinicia y, en el menú de arranque, abre **«Fotos de NaranjOS»** y arranca la foto anterior (apartado 10.2). Si arranca bien, el problema fue una actualización.

**Modo de rescate (consola de administrador sin contraseña de usuario).** Sirve para cambiar la contraseña de tu usuario o arreglar un fichero estropeado. Hace falta saber la contraseña del disco.

1. Reinicia. En el menú de arranque, selecciona la entrada de NaranjOS y pulsa **e**.
2. Con las flechas, baja hasta la línea que empieza por `linux` y añade al final, separado por un espacio: `systemd.unit=rescue.target`. Pulsa **Ctrl + X** (o F10) para arrancar.
3. Escribe la contraseña del disco. NaranjOS arranca en una consola de texto como administrador, **sin pedir ninguna otra contraseña**.
4. Si te dice que el sistema es de solo lectura, escribe `mount -o remount,rw /`.
5. Cambia la contraseña con `passwd <tu usuario>` (si no recuerdas cómo se llama tu usuario, `ls /home`).
6. Reinicia con `reboot`.

**Desde la sesión en vivo** (si el sistema ni siquiera arranca): inicia el USB de NaranjOS, abre una terminal y escribe, cambiando `<partición>` por la que `lsblk -f` muestre con la etiqueta `NARANJOS_CIFRADO`:

    sudo cryptsetup open /dev/<partición> naranjos
    sudo mount -o subvol=@ /dev/mapper/naranjos /mnt
    sudo chroot /mnt passwd <tu usuario>
    sudo umount /mnt
    sudo cryptsetup close naranjos

> **Probado a medias.** Llegar a la consola de rescate con `systemd.unit=rescue.target` se probó en el portátil del autor (8 de diciembre). El resto (el cambio de contraseña con `passwd` y el método desde la sesión en vivo con `chroot`) sale de cómo instala NaranjOS y no se ha ejecutado en un PC real. Haz una prueba tranquila antes de necesitarlos.

## 23. Problemas frecuentes

- **No se abre nada al pulsar un atajo:** abre una terminal con Super + Enter y mira si el programa existe con `which <programa>`.
- **Aviso rojo arriba de la pantalla:** hay un error en tu `hyprland.lua`. El aviso dice la línea. Corrígela; Hyprland recarga solo al guardar (o Super + Shift + R).
- **Tras actualizar quedan pocos atajos:** Super + Shift + R recarga el escritorio.
- **Algo se rompió tras actualizar:** reinicia y arranca desde una «Foto de NaranjOS» (apartado 10).
- **Un programa instalado desde Flathub no sale en el lanzador:** cierra la sesión y vuelve a entrar. Mientras, `flatpak run <id>`.
- **Un `.deb` instalado con zumo no abre:** mira qué librería dice que falta y busca quién la trae: `zumo busca <librería>`.
- **Volver a la consola sin cerrar Hyprland:** Ctrl + Alt + **Fn** + F2 (en muchos portátiles las teclas F necesitan Fn). Para volver: Ctrl + Alt + Fn + F1.
- **No puedo apagar desde el menú:** comprueba que polkit funciona con `systemctl status polkit`.
- **Unos cascos Bluetooth no se conectan o suenan mal:** apartado 12 (`bluetoothctl list` para ver el adaptador; elige el perfil A2DP en el mezclador, Super + Ctrl + A).
- **VirtualBox dice que no puede entrar en modo VMX:** apartado 20.3 (descarga `kvm_intel` o `kvm_amd`).
- **No suena nada:** `wpctl status` debe mostrar tu tarjeta. Si no aparece, cierra sesión y vuelve a entrar. Comprueba también que no esté en silencio.
- **Enchufo un USB (ratón, memoria…) y no funciona:** está bloqueado por seguridad. Super + Ctrl + U lo permite; NaranjOS lo recordará.
- **Una WiFi pública no carga su página de acceso:** `naranjos-peel portal` (y luego `naranjos-peel portal fin`).
- **La pantalla de inicio de sesión no aparece o falla:** Ctrl + Alt + Fn + F2, inicia sesión ahí y desactívala con `sudo systemctl disable greetd`.
- **Un programa se cuelga:** un aviso te lo dice, con «Ver por qué».
- **El fondo no se ve (máquina virtual):** NaranjOS usa una alternativa sin 3D; si sigue sin verse, mira `~/.cache/naranjos/fondo.log`.
- **Quiero volver a la configuración de fábrica del escritorio:** `naranjos-config-usuario --forzar` (guarda lo tuyo como `.anterior`).

- **Un disco de Windows (NTFS) no se abre o está en solo lectura:** Windows lo dejó marcado como «en uso»; apaga Windows con Mayús + Apagar o desactiva el «inicio rápido» (apartado 16.3).
- **No puedo imprimir:** instala el servicio con `zumo instala naranjos-impresion` y añade tu impresora (apartado 15.1). Mientras tanto, guarda el documento como PDF y úsalo desde otro equipo.
- **El equipo tiene una NVIDIA y el escritorio va lento o sin 3D:** `naranjos-graficos` dice qué controlador usa cada gráfica; si la NVIDIA no tiene, `naranjos-graficos nvidia` (apartado 18).
- **Tras actualizar sale «El kernel … aún no tiene el driver de NVIDIA»:** no reinicies todavía y vuelve a lanzar `zumo actualiza` más tarde (apartado 18.3).
- **Steam no abre con la NVIDIA en un portátil con dos gráficas:** apartado 18.4.
- **Me quedé sin espacio:** `naranjos disco` enseña qué ocupa; con Btrfs, `sudo btrfs filesystem usage /` dice lo que queda de verdad (apartado 16.5).

- **Olvidé la contraseña de mi usuario:** apartado 19.7 (la del disco no se puede recuperar).
- **El equipo no arranca tras una actualización:** «Fotos de NaranjOS» en el menú de arranque (apartado 22.4).
- **La hora o la zona horaria están mal:** apartado 14.4.
- **El touchpad se mueve al revés:** apartado 13.5.
- **Quiero quitar NaranjOS y recuperar el disco:** apartado 2.7.
- **Instalé desde la ISO y me faltan cosas o este manual no coincide:** `zumo actualiza` (apartado 2.8).
- **En una videollamada no me ven, no me oyen o no puedo compartir pantalla:** apartado 15.2 (y `wpctl status` para el sonido).

Si nada de esto resuelve el problema, cuéntanoslo en https://github.com/DYeicob/naranjos-recetas/issues con el modelo de tu equipo y lo que ves.

Si tu problema no está aquí, mira *Preguntas frecuentes y ayuda* en la web (https://dyeicob.github.io/naranjos-recetas/preguntas.html) y, si sigue sin resolverse, cuéntalo en GitHub con el modelo de tu equipo (apartado 25). Para un fallo de **seguridad**, no uses una *issue* pública: sigue `SECURITY.md` del repositorio.

## 24. Referencia rápida

### 24.1 La orden `naranjos`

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

### 24.2 Dónde están las cosas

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
| Discos y USB conectados | `/run/media/<usuario>/<nombre>` |
| Datos de las apps de Flathub | `~/.var/app/` |
| Copias de seguridad | Donde tú las pongas (otro disco, apartado 17) |

### 24.3 Glosario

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
- **NTFS / exFAT:** el formato de disco de Windows / un formato que leen todos los sistemas (USB, tarjetas SD).
- **Proton (Steam Play):** la parte de Steam que ejecuta juegos de Windows en Linux.
- **PRIME:** cómo un portátil con dos gráficas usa la NVIDIA solo cuando se lo pides (`prime-run`).
- **restic:** programa de copias de seguridad cifradas, con versiones.
- **rsync:** copia una carpeta a otra poniéndola al día.
- **wheel:** el grupo de usuarios que pueden usar `sudo`.
- **Foto de fábrica:** la foto del sistema que hace el instalador al terminar; `naranjos-fabrica` vuelve a ella.
- **Modo de rescate:** arrancar solo con una consola de administrador para arreglar el sistema (apartado 22.4).
- **Zona horaria:** el sitio del mundo cuya hora usa el equipo (`Europe/Madrid`…).

### 24.4 Otras órdenes útiles

| Orden | Para qué |
|---|---|
| `zumo instala <nombre>` · `zumo busca` · `zumo quita` · `zumo actualiza` | Programas y actualizaciones (apartados 8 a 10) |
| `sudo fotos …` | Fotos del sistema (apartado 10) |
| `discos` · `formatea-usb` · `usb-iso` | Discos y USB (apartado 16) |
| `restic` · `rsync` | Copias de seguridad (apartado 17) |
| `naranjos-graficos` · `prime-run` · `nvidia-smi` | La gráfica y los juegos (apartado 18) |
| `passwd` · `sudo useradd` · `sudo userdel` | Cuentas (apartado 19) |
| `sudo naranjos-fabrica` | Restablecer o dejar el equipo para un nuevo dueño (apartado 10.3) |
| `naranjos-pantalla texto 1.25` · `naranjos-apariencia animaciones no` | Texto más grande, menos movimiento (apartado 7.5) |
| `brightnessctl set 50%` | Brillo desde la terminal (apartado 13.5) |

## 25. Licencias y ayuda

NaranjOS es software libre hecho con el software libre de otros proyectos, cada uno con su licencia. Las recetas y las herramientas de NaranjOS son GPL-3.0-or-later; el arte (logo y fondos) es CC BY-SA 4.0. La lista completa de paquetes, lo que no es libre y dónde está el código fuente de cada uno están en `LICENCIAS.md` (también en la web). NaranjOS no tiene garantía de ningún tipo.

- **Web:** https://dyeicob.github.io/naranjos-recetas/
- **Código y versiones:** https://github.com/DYeicob/naranjos-recetas
- **Errores y dudas:** https://github.com/DYeicob/naranjos-recetas/issues
- **Traducir NaranjOS:** `/usr/share/doc/naranjos/traducir.md`
- **Preguntas frecuentes:** https://dyeicob.github.io/naranjos-recetas/preguntas.html
- **Novedades:** https://dyeicob.github.io/naranjos-recetas/novedades.html
- **Qué funciona y qué falta:** https://dyeicob.github.io/naranjos-recetas/estado.html
- **Privacidad (qué sale de tu equipo):** https://dyeicob.github.io/naranjos-recetas/privacidad.html
- **Avisar de un fallo de seguridad:** `SECURITY.md` en el repositorio
- **Colaborar (probar, traducir, escribir recetas):** `CONTRIBUTING.md` en el repositorio
