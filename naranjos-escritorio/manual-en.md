# NaranjOS 0.1 «Semilla» manual

Welcome to NaranjOS. Open this manual with `naranjos-ayuda` or **Super + H**.
To move around: arrows or space to scroll, `/` to search and `q` to quit.

## 1. Getting started

1. On the NaranjOS login screen, type your user name and password.
   (If it is not enabled, log in on the console and type `start-hyprland`.)
2. The desktop opens.
3. Press **Super + Enter** to open a terminal or **Super + Space** to search for applications.
4. To leave: **Super + Escape** and choose «Log out».

The **Super** key is the Windows key.

## 2. Keyboard shortcuts

You can see them at any time with **Super + K**.

| Shortcut | What it does |
|---|---|
| Super + Enter | Open the terminal (foot) |
| Super + Space | Application launcher (fuzzel) |
| Super + B | Web browser (Firefox) |
| Super + K | Shortcut cheat sheet |
| Super + H | This manual |
| Super + Shift + B | Show / hide the bar |
| Super + Ctrl + W | Wi-Fi menu |
| Super + Ctrl + B | Bluetooth menu |
| Super + Ctrl + A | Sound mixer |
| Super + Ctrl + S | Security (naranjos-peel) |
| Super + Ctrl + V | Connect / disconnect the VPN |
| Super + Ctrl + U | Allow a blocked USB device |
| Super + Ctrl + I | Language |
| Super + W | Close the window |
| Super + F | Fullscreen |
| Super + Shift + F | Maximize |
| Super + T | Floating or tiled window |
| Super + J | Toggle the window split |
| Super + arrows | Move focus between windows |
| Super + Shift + arrows | Move the window |
| Super + left / right click | Drag / resize |
| Super + 1 … 0 | Go to workspace 1 … 10 |
| Super + Shift + 1 … 0 | Send the window to another workspace |
| Super + S / Super + Alt + S | Show the drawer / put the window in it |
| Super + Shift + S or Print | Capture an area of the screen |
| Shift + Print | Capture the whole screen |
| Super + L | Lock |
| Super + Escape | System menu (lock, log out, suspend, reboot, power off) |
| Super + Shift + Escape | Quit Hyprland immediately |
| Super + Shift + R | Reload the desktop |

## 3. How the desktop works

NaranjOS uses **Hyprland**, a tiling window manager: windows share the screen
by themselves, without overlapping. On top of it sits the NaranjOS layer:

| Part | Program | Configuration |
|---|---|---|
| Windows and shortcuts | Hyprland | `~/.config/hypr/hyprland.lua` |
| Top bar | Waybar | `~/.config/waybar/config.jsonc` and `style.css` |
| GTK app look | GTK 3 | `~/.config/gtk-3.0/settings.ini` |
| Wallpaper | hyprpaper | `~/.config/hypr/hyprpaper.conf` |
| Lock screen | hyprlock | `~/.config/hypr/hyprlock.conf` |
| Idle | hypridle | `~/.config/hypr/hypridle.conf` |
| Notifications | mako | `~/.config/mako/config` |
| Launcher | fuzzel | `~/.config/fuzzel/fuzzel.ini` |
| Terminal | foot | `~/.config/foot/foot.ini` |
| Shell | zsh | `~/.zshrc` |

The NaranjOS base lives in `/usr/share/naranjos/hypr/naranjos.lua` and is updated with
the system. **Do not edit it**: put your changes in `~/.config/hypr/hyprland.lua`, below
the line that loads the base. Whatever you write there overrides the base.

Your personal folders (Downloads, Documents, Pictures, Music and Videos) are created automatically when you
log in, named in your language, and applications use them to save files. They are listed in
`~/.config/user-dirs.dirs` (you can change them there).

If you break something, `naranjos-config-usuario --forzar` restores the original
NaranjOS configuration (yours is kept with the `.anterior` extension).

## 4. The top bar

From left to right:

- **NaranjOS**: opens the application launcher.
- **Workspaces 1–5**: the active one is orange. Click one to go there.
- **Active window**: its title.
- **Clock**, in the middle. Click it for the full date; hover it for the calendar.
- **Shield**: security (naranjos-peel). Orange = all good, yellow = something to check, red = firewall off
  or VPN down. With the VPN connected a padlock appears next to it. Right click: connect or disconnect the VPN.
- **Bluetooth**: click to open the Bluetooth menu (bluetui).
- **Volume**: mouse wheel to turn it up or down, click for the mixer (wiremix),
  right click to mute.
- **Network**: click to open the Wi-Fi menu (impala): choose the network with the arrows and press Enter.
- **Brightness**: scroll over it to change it.
- **Battery**, **processor** and **memory**.
- **Power button**: the system menu.

**Super + Shift + B** hides or shows it again.

### Sound, Wi-Fi and Bluetooth

Sound is handled by **PipeWire**. The laptop volume keys always work,
even on the lock screen. From the terminal: `wpctl status` shows the devices
and `wpctl set-volume @DEFAULT_AUDIO_SINK@ 50%` changes the volume.

The Wi-Fi, Bluetooth and sound menus open in a floating window. In all of them
you move with the arrows, **Enter** selects and **q** or **Esc** closes; **?** shows their help.

## 5. Wallpapers

The NaranjOS wallpapers are in `/usr/share/backgrounds/naranjos/`:

| File | Wallpaper |
|---|---|
| `naranjos-01.jpg` | Pincelada · brushstroke (default) |
| `naranjos-02.jpg` | Órbita · orbit |
| `naranjos-03.jpg` | Gajo · segment |
| `naranjos-04.jpg` | Onda · wave |
| `naranjos-05.jpg` | Tinta · ink |
| `naranjos-06.jpg` | Topográfico · topographic |
| `naranjos-07.jpg` | Huerto · orchard |
| `naranjos-bloqueo.jpg` | Lock screen |

To change it, edit the `path` line in `~/.config/hypr/hyprpaper.conf` and log in to Hyprland again.
`path` can also be the whole folder: with `timeout = 600` the wallpaper changes every 10 minutes.

## 6. Idle

- After 2.5 minutes the brightness goes down.
- After 5 minutes the session is locked.
- After 5.5 minutes the screen turns off.

Change it in `~/.config/hypr/hypridle.conf`.

## 7. Screenshots

They are saved in `Screenshots`, inside your pictures folder, and also copied to the
clipboard, ready to paste.

## 8. The terminal: zsh

zsh is the NaranjOS shell. The prompt looks like this:

    yeicob@naranjos ~/project (main) ❯

- The git branch is shown in brackets when you are inside a repository.
- The ❯ symbol turns **red** if the last command failed.
- The grey suggestions come from your history: **right arrow** accepts them.
- **Up arrow** searches the history for what you have started typing.
- **Tab** opens a completion menu you move through with the arrows.

Your aliases and settings go in `~/.zshrc`. The base is in `/etc/zsh/zshrc`.

Copy and paste from the terminal: `wl-copy < file` and `wl-paste > file`.

## 9. The store: Flatpak and Flathub

Graphical applications (Firefox, LibreOffice, GIMP, Spotify, Discord…) are installed from
**Flathub**, which is already set up:

| Command | What it does |
|---|---|
| `flatpak search <text>` | Search for applications |
| `flatpak install flathub <id>` | Install (e.g. `org.mozilla.firefox`) |
| `flatpak update` | Update all applications |
| `flatpak uninstall <id>` | Uninstall |
| `flatpak list --app` | List the installed ones |

Installed applications show up in the launcher (Super + Space) after logging in again.
To share your screen (Meet, Discord…) the app lets you choose: click the screen you
want to share (an orange frame appears).

## 9b. zumo, the package manager

zumo's commands are in Spanish for now (an English version is coming):

| Command | What it does |
|---|---|
| `zumo busca <text>` | Search for programs |
| `zumo instala <package>` | Install |
| `zumo quita <package>` | Uninstall |
| `zumo actualiza` | Update the whole system |
| `zumo info <package>` | Information about a package |
| `zumo limpia` | Remove what is not needed |
| `zumo ayuda` | All the commands |

## 9c. Security: NaranjOS peel

`naranjos-peel` is the NaranjOS security centre (**Super + Ctrl + S** or the shield on the bar).
Out of the box: a firewall with all incoming traffic closed, an antivirus watching your downloads, a daily
rootkit detector, USB protection (unknown devices do not work until you allow them with **Super + Ctrl + U**), encrypted DNS (Quad9), random Wi-Fi
MAC address, an invisible computer on the local network and a hardened kernel.

| Command | What it does |
|---|---|
| `naranjos-peel` | Status of everything |
| `naranjos-peel abre 22/tcp` | Open an incoming port |
| `naranjos-peel cierra 22/tcp` | Close it |
| `naranjos-peel red-local si` | Show printers / Chromecast by name (`red-local no` to hide again) |
| `naranjos-peel portal` | Hotel/train Wi-Fi with a login page (`portal fin` when done) |
| `naranjos-peel antivirus` | Antivirus status (`analiza`, `cuarentena`…) |
| `naranjos-peel auditoria` | Full audit with Lynis |

### VPN (free)

NaranjOS ships its own VPN on top of WireGuard, with a **kill switch**: while it is connected, if the
tunnel goes down nothing goes out to the Internet. To get it for free with Proton VPN (0 €, no card):

1. Create a free account at https://account.protonvpn.com
2. Downloads → WireGuard configuration → platform «GNU/Linux» → a free server → Create, and download the `.conf`.
3. `naranjos-peel vpn importa ~/Downloads/<file>.conf proton`
4. **Super + Ctrl + V** (or `naranjos-peel vpn conecta`) to connect and disconnect.

Any WireGuard file works (from another provider or from your router). `naranjos-peel vpn arranque si`
connects it automatically at boot.

Full guide: `less /usr/share/doc/naranjos/en/peel.md`

## 9d. Language

NaranjOS can be used in several languages. Press **Super + Ctrl + I** and pick yours, or in a terminal:

| Command | What it does |
|---|---|
| `naranjos-idioma` | Current language and list of languages (★ = NaranjOS already translated) |
| `naranjos-idioma en` | Changes **your** language (saved in `~/.config/locale.conf`) |
| `naranjos-idioma --sistema en` | Changes the system language: login screen and new users |

You will see the change after logging out and in again. Programs (Firefox, GTK apps…) change
language too. Want to translate NaranjOS into yours? See `/usr/share/doc/naranjos/traducir.md`.

## 9e. Everyday tools

- **Clipboard** (Super + V): what you copied recently, text and images. Only on your computer; `naranjos-portapapeles borra` empties it.
- **Emojis** (Super + .): search in Spanish or English; it is typed where you are.
- **Text on screen** (Super + Ctrl + O): select an area and its text goes to the clipboard (offline).
- **Dictation** (Super + Ctrl + D): speak and press again; the text is typed for you. All on your computer (whisper.cpp).
- **Screen recording** (Alt + Print an area, Alt + Shift + Print everything): saved in `Videos/Grabaciones`; the red dot in the bar stops it.
- **Reminders** (Super + Ctrl + R): `naranjos-recuerda "call Ana" at 18:30`, `… in 20m`, `… tomorrow 9:00`.
- **Weather**: `naranjos-tiempo ciudad London` and it shows in the bar (Open-Meteo, free, no account).
- **The sea** (wind, gusts, waves, period, tides): `naranjos-mar` prints the table in the terminal; `naranjos-mar lugar` picks among example places in Galicia, `naranjos-mar añade` saves your own and `naranjos-mar web` opens a page with charts. With a place chosen it shows in the bar. Data from Open-Meteo.com (CC BY 4.0). **Indicative only:** tides and currents are about 8 km and do not replace the official forecast or the nautical almanac.
- **Per-monitor workspaces**: with several monitors, `naranjos-escritorios separados` gives each one its own workspaces and KEEPS them (Super + 1…0 goes to that monitor's; the first monitor NaranjOS knows uses 1-10, the second 11-20…). Each monitor is recognised by its model and serial number, so if you unplug one, or plug them in a different order, nobody changes workspaces; the unplugged monitor's workspaces (with their windows) move to another one and come back by themselves when you reconnect it (meanwhile, Super + mouse wheel reaches them). `naranjos-escritorios estado` shows which workspaces each monitor has, `naranjos-escritorios olvida` forgets that split and `naranjos-escritorios compartidos` puts it back as before.
- **Screen** (Super + Ctrl + P): text size, each monitor's scale and the bar's position or transparency.
- **Light / dark mode** (Super + Ctrl + Shift + T): every citrus has a light version.
- **Web apps**: `naranjos-webapp crea "WhatsApp" https://web.whatsapp.com` (own window, in the menu).
- **Reset**: `naranjos-restablece barra` (or `todo`) goes back to NaranjOS's settings and keeps yours as a copy.
- **Security key**: `naranjos-llave registra` and `sudo naranjos-llave activa` to use a FIDO2 key for sudo and the lock screen.
- **Windows**: each app opens again on the workspace where you left it (`naranjos-ventanas olvida` to start over).
- **Add-ons**: `naranjos-complementos instala <git-url>` adds other people's shortcuts or commands (it shows you what it brings first).
- **Coding**: `nvim` (Neovim with the theme's colours), `lazygit`, `lazydocker`, `btop` and `mise` (language versions).

## 9f. More tools

- **Recommended apps** (Super + Shift + A): Obsidian, LibreOffice, Kdenlive, GIMP, Steam, virtual machines… in one click.
- **Keep awake** (Super + Ctrl + C) and **screensaver** (after 4 minutes; any key removes it).
- **Your own theme**: `naranjos-tema crea "My theme" 8a2be2` (dark and light); it lives in `~/.local/share/naranjos/temas`.
- **Font**: `naranjos-pantalla fuente "Name"` (or Super + Ctrl + P → Change the font).
- **Terminal**: `cd` learns your folders (zoxide), Ctrl + R searches history (fzf), `ls`/`ll`/`lt` with icons (eza),
  `ver file` (bat), `rg` and `fd` to search; plus `comprime`, `descomprime`, `convierte`, `video-ligero`, `usb-iso`, `formatea-usb`.
- **Containers**: rootless Podman (the `docker` command works too) and `lazydocker` to see them.
- **Tailscale**: `naranjos-tailscale activa` joins your computers in a private network (free).
- **Boot**: the NaranjOS orange while booting; `sudo naranjos-inicio bonito` logs in by itself and asks for your password on the
  lock screen. In the boot menu, «modo texto» shows the messages if something fails.

## 10. Common problems

- **Nothing opens when I press a shortcut:** open a terminal with Super + Enter and check that
  the program exists with `which <program>`.
- **A red warning appears at the top of the screen:** there is an error in your `hyprland.lua`. The
  warning tells you the line. Fix it; Hyprland reloads by itself when you save (or press Super + Shift + R).
- **Only a few shortcuts work after an update:** press Super + Shift + R to reload the desktop.
- **Go to the console without closing Hyprland:** Ctrl + Alt + **Fn** + F2 (on MSI laptops
  the F keys need Fn). To come back: Ctrl + Alt + Fn + F1.
- **I can't power off from the menu:** check that polkit works with `systemctl status polkit`.
- **No sound:** `wpctl status` must show your sound card. If it doesn't, log out and in again
  (sound starts with the session). Also check it isn't muted.
- **I plug in a USB device (mouse, stick…) and it does not work:** it is blocked for security. Press
  **Super + Ctrl + U** and allow it; NaranjOS will remember it.
- **A public Wi-Fi doesn't load its login page:** `naranjos-peel portal` (then `naranjos-peel portal fin`).
- **The login screen doesn't appear or fails:** press Ctrl + Alt + Fn + F2, log in there
  and disable it with `sudo systemctl disable greetd`.

## 11. Coming next

- Tray icons on the bar.
- zumo in several languages.
- The ISO installer.
- NVIDIA driver for the dedicated graphics card.

## 9g. What's new in phase 6q (everything from Omarchy 4.5)

- **The single command:** `naranjos` opens the menu; `naranjos ayuda` lists every command (Tab completes them). Examples: `naranjos tema pon lima`, `naranjos red`, `naranjos reloj añade`, `naranjos actualiza`.
- **Appearance** (Super + Alt + A): theme and wallpaper with preview, light or dark mode, font, text size, bar, opaque, transparent or glassy windows, corners, animations and the lock screen.
- **Layouts** (Super + Ctrl + L): each workspace can be tiling, scrolling or floating. **Desktop mode** (menu → Appearance): everything floating with a dock, like a classic desktop.
- **Dock** (Super + Alt + D): pinned and open apps plus the menu. Right-click an icon to pin it. **Super + M** minimizes; **Super + Shift + M** brings a minimized window back.
- **Quick panels** (Super + Ctrl + 1…5): network, Bluetooth, sound, power and notifications.
- **Network with NetworkManager:** `sudo naranjos-red usa networkmanager` (brings your saved Wi-Fi networks; if there is no connection within 40 s it goes back to iwd by itself). The network panel has nearby Wi-Fi, status, ping, speed test, live traffic, DNS (Cloudflare, Quad9, Google, Mullvad), Wi-Fi sharing by QR, 2.4/5 GHz band, enterprise Wi-Fi and captive portals (warning in the bar). To go back: `sudo naranjos-red usa iwd`.
- **Notifications:** Super + , opens the last one; Ctrl for its actions; Alt dismisses it; Ctrl + Alt: do not disturb (also with the bell in the bar); Super + Shift + Alt + , shows the last ten.
- **Bar:** music (click: pause; wheel: next/previous), microphone, keyboard language, NaranjOS updates, world clock (right-click to add cities), captive portal, remote sessions and the week number in the clock.
- **Screenshots:** the notification has «Open» and «Edit» (arrows, text, blur). **QR:** Super + Ctrl + Q reads a QR code from the screen and copies it (without saving it in the history).
- **Camera:** Super + Ctrl + M records the camera; Super + Ctrl + Alt + M puts it in a small window on top of everything for your screen recordings.
- **Video and slides:** `naranjos-recorta video.mp4 1:20 3:05` trims without losing quality; `naranjos-diapos talk.md` turns a Markdown file (slides separated by `---`) into a presentation with the theme colours (Ctrl + P → PDF).
- **World clock:** Super + Ctrl + Alt + E.
- **Power:** a different profile on charger and on battery (Super + Ctrl + E); applied automatically when you plug in or unplug.
- **System:** compressed memory (zram), systemd-oomd (a program that eats all the memory gets closed on its own), a warning when a program crashes with «See why», a low disk space warning before updating, disk and network speed tests, default kernel (`sudo naranjos-arranque kernel`), both Shift keys = Caps Lock, keyboard backlight with Ctrl + brightness, brightness of external monitors (DDC/CI) and screen mirroring (`naranjos-pantalla espejo`).
- **SSH:** `sudo naranjos-ssh servidor activa` (keys only, never passwords) and `naranjos-ssh agente activa`. **Another computer:** `naranjos-remoto` opens its programs here over SSH (waypipe).
- **tmux:** with Ctrl + a as prefix and the NaranjOS colours (cheat sheet: Super + Alt + K).
- **Games:** `naranjos-apps juegos` (Steam, RetroArch, Lutris and Heroic). **Service web apps:** menu → Utilities (Microsoft 365, Slack, WhatsApp…; just the shortcut).
- **Fingerprint** (if your computer has a reader): `naranjos-huella guarda` and `sudo naranjos-huella activa`.
- **Local AI (optional):** `naranjos-ia instala` downloads Ollama into your user only; free, no accounts and nothing leaves your computer. NaranjOS doesn't ship it by default.
