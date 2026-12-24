# Privacidad: qué sale de tu equipo

NaranjOS no tiene cuentas, no tiene publicidad y **no incluye ningún programa de telemetría**: no envía estadísticas de uso ni informes de errores. Su código es público, así que puedes comprobarlo. Lo que sigue es todo lo que NaranjOS hace por su cuenta con Internet, para que sepas qué ve cada servicio. Los programas que instales (Firefox, Steam, Discord…) tienen sus propias condiciones.

| Qué | A quién se conecta | Qué recibe | Cuándo | Cómo evitarlo |
|---|---|---|---|---|
| **La hora** | `es.pool.ntp.org` (de reserva, `time.cloudflare.com` y `time1.google.com`) | Tu dirección IP | Al conectarte y cada cierto tiempo | `sudo systemctl disable --now systemd-timesyncd` (la hora deja de ajustarse sola) |
| **Los nombres de las webs** (DNS) | Cloudflare (`1.1.1.1`) y, de reserva, Quad9 (`9.9.9.9`) | Los nombres de los sitios que visitas, **cifrados** entre tu equipo y ellos si la red lo permite; ellos sí los ven | Siempre que abres una web o un programa de red | Una VPN (apartado 11.2 del manual) o cambiar de servidor DNS. `naranjos-peel dns estricto` obliga a cifrar |
| **Actualizar** (`zumo`) | GitHub (el repositorio de NaranjOS, `releases/download/naranjos-core`); Flathub si usas apps de Flathub | Tu IP y los paquetes que descargas | Cuando ejecutas `zumo actualiza`, `zumo instala`… | No actualizar. El repositorio es público y no pide cuenta |
| **Aviso de novedades** (barra) | GitHub | Tu IP (pregunta si hay cambios en el repositorio de recetas) | Como mucho cada 6 horas, y solo si tienes clonado `~/naranjos-recetas` | No tener ese repositorio clonado (el usuario normal no lo tiene) |
| **Antivirus** (ClamAV) | `database.clamav.net` | Tu IP (descarga las firmas de virus) | Unos minutos tras arrancar y cada 6 horas | `sudo systemctl disable --now naranjos-firmas.timer` (las firmas dejan de actualizarse); el cortafuegos no se ve afectado |
| **El tiempo y el mar** (barra) | Open-Meteo (`api.open-meteo.com`, `marine-api.open-meteo.com`, `geocoding-api.open-meteo.com`) | Solo las **coordenadas de la ciudad que elijas** y tu IP | Cada 30 minutos; **sin ciudad elegida no se conecta a nada** | No elegir ciudad, o quitar el módulo de la barra |
| **La IA local** (`naranjos-ia`) | GitHub (descarga Ollama y opencode) y, al bajar un modelo, el servidor de modelos de Ollama | Tu IP y lo que descargas; **nada de lo que escribes al chat sale de tu equipo** | Solo si la instalas y la usas. No viene de serie | No instalarla (`naranjos-ia quita`) |
| **El asistente de voz** (`naranjos-asistente`) | `huggingface.co` (solo al bajar los modelos); Open-Meteo (el tiempo); la web que le pidas abrir; OpenRouter (solo si activas ese servidor opcional) | Tu IP y lo que descargas; Open-Meteo recibe la ciudad; con OpenRouter, el texto que escribes y lo que le hayas pedido que recuerde, pasado antes por un filtro (`redact()`). **Sin OpenRouter, ni el audio ni lo que le dices o escribes salen de tu equipo** | Los modelos, solo si aceptas la descarga; lo demás, solo cuando se lo pides. Nada se envía sin que lo pidas | No aceptar las descargas, no pedirle el tiempo ni webs, o quitarlo (`zumo quita naranjos-asistente`) |
| **El dictado** | Ninguno | Nada: funciona sin Internet, en tu equipo (whisper.cpp) | — | — |
| **La VPN** | El proveedor cuyo `.conf` importes (por ejemplo Proton VPN) | Todo tu tráfico, como con cualquier VPN | Solo si la conectas | No conectarla. NaranjOS no trae ninguna cuenta ni proveedor |
| **Tailscale** | El servicio de Tailscale | Lo que ese servicio recibe al unir tus equipos | Solo si lo activas (`naranjos-tailscale activa`) | No activarlo |

## Lo que NO sale

- **Tus ficheros, contraseñas, claves e historiales.** NaranjOS no los sube a ningún sitio. Las copias de seguridad (apartado 17 del manual) las guardas tú, donde tú quieras.
- **Lo que escribes o dictas.** El dictado, la IA local y el asistente de voz funcionan en tu equipo (la única excepción es OpenRouter, que solo se usa si lo activas). El audio del asistente no se guarda; de tu voz solo queda una huella si la das de alta. Solo si se lo pides, Savia guarda en tu equipo tus recordatorios y hasta 40 datos que le pidas recordar (`~/.local/share/asistente/recordatorios.db` y `memoria.db`; nunca claves, códigos ni tarjetas): se borran con «cancela…» y «olvida…», o borrando esos ficheros.
- **Quién eres.** No hay cuentas: el repositorio y las descargas no piden registro.

## Lo que sí puede verse desde fuera

- **Tu dirección IP** la ve cualquier servicio al que te conectes (la lista de arriba y cualquier web). Una VPN la cambia por la de su servidor, pero entonces es la VPN la que lo ve todo.
- **El nombre del equipo** puede verse en la red local si la compartes. NaranjOS tiene desactivados LLMNR y mDNS, así que en una WiFi pública no se anuncia el nombre del equipo.
- **El disco está cifrado** (LUKS2): si pierdes el equipo apagado, quien lo encuentre no puede leer el disco sin la contraseña del disco.

## ¿Algo no cuadra?

Si ves que NaranjOS se conecta a algo que no sale en esta lista, es un fallo de documentación o de privacidad: cuéntanoslo en [GitHub](https://github.com/DYeicob/naranjos-recetas/issues) (o, si es grave, por el canal privado de [`SECURITY.md`](https://github.com/DYeicob/naranjos-recetas/blob/main/SECURITY.md)).
<!--EN-->
# Privacy: what leaves your computer

NaranjOS has no accounts, no ads and **includes no telemetry program at all**: it sends no usage statistics or error reports. Its code is public, so you can check. What follows is everything NaranjOS does on its own with the Internet, so you know what each service sees. The programs you install (Firefox, Steam, Discord…) have their own terms.

| What | Who it connects to | What it receives | When | How to avoid it |
|---|---|---|---|---|
| **The time** | `es.pool.ntp.org` (as backup, `time.cloudflare.com` and `time1.google.com`) | Your IP address | When you connect and every so often | `sudo systemctl disable --now systemd-timesyncd` (the clock stops adjusting itself) |
| **Website names** (DNS) | Cloudflare (`1.1.1.1`) and, as backup, Quad9 (`9.9.9.9`) | The names of the sites you visit, **encrypted** between your computer and them when the network allows it; they do see them | Whenever you open a website or a network program | A VPN (section 11.2 of the manual) or another DNS server. `naranjos-peel dns estricto` forces encryption |
| **Updating** (`zumo`) | GitHub (the NaranjOS repository, `releases/download/naranjos-core`); Flathub if you use Flathub apps | Your IP and the packages you download | When you run `zumo actualiza`, `zumo instala`… | Do not update. The repository is public and needs no account |
| **News notice** (bar) | GitHub | Your IP (it asks whether the recipes repository changed) | At most every 6 hours, and only if you have `~/naranjos-recetas` cloned | Not having that repository cloned (a normal user does not) |
| **Antivirus** (ClamAV) | `database.clamav.net` | Your IP (it downloads virus signatures) | A few minutes after boot and every 6 hours | `sudo systemctl disable --now naranjos-firmas.timer` (signatures stop updating); the firewall is not affected |
| **Weather and sea** (bar) | Open-Meteo (`api.open-meteo.com`, `marine-api.open-meteo.com`, `geocoding-api.open-meteo.com`) | Only the **coordinates of the city you pick** and your IP | Every 30 minutes; **with no city picked it connects to nothing** | Do not pick a city, or remove the module from the bar |
| **Local AI** (`naranjos-ia`) | GitHub (downloads Ollama and opencode) and, when downloading a model, Ollama's model server | Your IP and what you download; **nothing you type into the chat leaves your computer** | Only if you install and use it. It does not come by default | Do not install it (`naranjos-ia quita`) |
| **The voice assistant** (`naranjos-asistente`) | `huggingface.co` (only when downloading the models); Open-Meteo (the weather); the website you ask it to open; OpenRouter (only if you turn on that optional server) | Your IP and what you download; Open-Meteo receives the city; with OpenRouter, the text you type and what you have asked it to remember, passed first through a filter (`redact()`). **Without OpenRouter, neither the audio nor what you say or type leaves your computer** | The models, only if you accept the download; the rest, only when you ask. Nothing is sent unless you ask | Do not accept the downloads, do not ask it for the weather or websites, or remove it (`zumo quita naranjos-asistente`) |
| **Dictation** | None | Nothing: it works offline, on your computer (whisper.cpp) | — | — |
| **The VPN** | The provider whose `.conf` you import (for example Proton VPN) | All your traffic, as with any VPN | Only if you connect it | Do not connect it. NaranjOS ships no account or provider |
| **Tailscale** | The Tailscale service | What that service receives when linking your computers | Only if you turn it on (`naranjos-tailscale activa`) | Do not turn it on |

## What does NOT leave

- **Your files, passwords, keys and histories.** NaranjOS uploads them nowhere. Backups (section 17 of the manual) are yours, kept wherever you choose.
- **What you type or dictate.** Dictation, local AI and the voice assistant run on your computer (the only exception is OpenRouter, which is used only if you turn it on). The assistant's audio is not saved; of your voice only a fingerprint remains if you register it. Only if you ask it to, Savia stores on your computer your reminders and up to 40 items you ask it to remember (`~/.local/share/asistente/recordatorios.db` and `memoria.db`; never passwords, codes or cards): they are deleted with "cancela…" and "olvida…", or by deleting those files.
- **Who you are.** There are no accounts: the repository and downloads ask for no registration.

## What can be seen from outside

- **Your IP address** is seen by any service you connect to (the list above and any website). A VPN swaps it for its server's, but then the VPN sees everything.
- **The computer's name** can be seen on the local network if you share it. NaranjOS has LLMNR and mDNS turned off, so on public WiFi the computer's name is not announced.
- **The disk is encrypted** (LUKS2): if you lose the computer while off, whoever finds it cannot read the disk without the disk password.

## Something does not add up?

If you see NaranjOS connect to something that is not in this list, it is a documentation or privacy bug: tell us on [GitHub](https://github.com/DYeicob/naranjos-recetas/issues) (or, if serious, through the private channel in [`SECURITY.md`](https://github.com/DYeicob/naranjos-recetas/blob/main/SECURITY.md)).
