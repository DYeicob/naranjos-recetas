# NaranjOS 0.1 "Semilla" Manual

Welcome to NaranjOS. This manual opens with `naranjos-ayuda` or with **Super + H**; there is also a PDF version on the website to read or print.
To move around it in the terminal: arrow keys or space to go forward, `/` to search and `q` to quit.

## 1. What NaranjOS is

NaranjOS is a Linux distribution built from scratch, package by package, from *Linux From Scratch* 13.1 (with systemd). It is not a clone of another distribution: every program is compiled and packaged in-house, and the code of everything is published.

What makes it different:

- **A complete, coherent desktop.** Hyprland (tiling windows), a bar, a launcher, notifications, a lock screen and a dock, all sharing the same colours: dark and orange, in seven citrus themes (orange, lemon, lime, grapefruit, blood orange, orange blossom and breeze), each in a dark and a light version.
- **One command to manage everything:** `naranjos`. And a package manager of its own, **zumo**, which installs from the NaranjOS repository, from Flathub or from a file you downloaded.
- **Security out of the box** (NaranjOS peel): firewall, antivirus, USB protection, encrypted DNS, a VPN with a *kill switch*, an encrypted disk and Secure Boot.
- **A way back:** a "snapshot" of the system is taken before every update; if something goes wrong, you boot from the snapshot.
- **17 languages.** The system, the installer and the commands are translated; this manual is in Spanish and English.
- **No accounts, no money.** Nothing it ships asks you to register or pay, and nothing of yours leaves your computer.

> **Status.** NaranjOS 0.1 is the first public release and comes without warranty. What works and what has not been tested yet is on the "Status" page of the website.

### What works and what does not, at a glance

If you plan to use NaranjOS as your everyday system, read this table before installing. It is the short version of the *Status* page of the website.

| Area | Situation |
|---|---|
| Desktop, themes, shortcuts, bar, dock | **Works**; used daily on the author's laptop |
| Installing from the ISO | Tested in virtual machines (QEMU) and with installed systems in French and Japanese. **Not tested from a USB stick on a real PC** |
| Updating and going back (system snapshots) | **Works** |
| Security (peel, encrypted disk, Secure Boot) | **Works**; with Secure Boot the installer creates a key of your own for your computer (section 2.5) |
| Programs (repository, Flathub, `.deb`, AppImage) | **Works**. Whether a `.deb` or AppImage starts depends on the libraries it brings or lacks |
| Languages | 17, but except for Galician no native speaker has reviewed them. The manual is only in Spanish and English |
| Modern printers (IPP) and Brother lasers (`brlaser`) | **Works**: tested with a Brother HL-1110 over USB. Other models, not tested |
| HP (HPLIP), Canon and other printers with their own driver | **Do not work** yet |
| Scanners | There is **no** scanning service |
| Steam and games | NVIDIA has been tested on the author's laptop; Steam and games, **not tested in depth** (section 18) |
| Windows programs | **No Wine**; there are alternatives (section 18.5) |
| Accessibility | Bigger text, scaling, light themes and fewer animations. **No** screen reader, magnifier, on-screen keyboard or cursor size (section 7.5) |
| Backups (restic, rsync) and NTFS disks | New recipes, **not used in depth** |
| Hibernating, the rescue console and a video call with screen sharing | **Tested** on the author's laptop (8 December): it hibernated and came back where it was; the rescue console was reached; and a video call with Jitsi in Firefox with camera, microphone and screen |
| Two monitors, hibernating with a lot of memory, rescuing from the live session, uninstalling next to Windows | Explained in the manual, **not tested on a real PC** |
| Docker | NaranjOS uses Podman, which is compatible (section 20.3) |
| Virtual machines (VirtualBox) | **Works**: tested with a Debian virtual machine. No Extension Pack, Guest Additions or screen recording (section 20.3) |
| Bluetooth (headphones) | **Works**: tested with headphones on the author's laptop (section 12) |
| Savia, the voice assistant (Super + A) | **New, not tested in depth.** It runs on your computer, with no cloud; the first time it downloads its models (about 5.6 GB in total, section 15.3) |
| Other computers | 64-bit PCs (x86_64) with UEFI only; no ARM, no Apple Silicon, no old BIOS |

If something under "does not work" or "not tested" matters a lot to you, **do not wipe your current system**: install NaranjOS next to it (section 2.6) and switch over completely once you have checked that it suits you.

### How to read this manual

Terminal commands look like this: `zumo busca firefox`. Keyboard shortcuts look like this: **Super + Enter**. The **Super** key is the Windows key (on a Mac, Cmd). If in doubt, **Super + K** shows all the shortcuts and `naranjos ayuda` all the commands.

**What is tested and what is not.** This is the first release and comes with no warranty. The *Status* page of the website (https://dyeicob.github.io/naranjos-recetas/estado.html) says what has been tested and what has not (for example, the install image has not yet been tested on a real PC). The most repeated questions are in *Frequently asked questions* (https://dyeicob.github.io/naranjos-recetas/preguntas.html) and what changes in each version, in *News* (https://dyeicob.github.io/naranjos-recetas/novedades.html).

## 2. Installing NaranjOS

> **Careful:** installing an operating system can erase data. The installer warns you before touching anything and asks you to type `SI` (yes), but back up anything important first.

### 2.1 What you need

- An **x86_64 PC with UEFI** (old BIOS-only machines, ARM and Apple Silicon are not supported).
- A **USB stick of 4 GB or more** (it is erased completely).
- **At least 25 GB free** on the disk where you will install.
- Internet, to update and to install applications.
- Secure Boot can stay on, but the first time you must enrol the NaranjOS key (section 2.4).

### 2.2 Download and check the image

On the Releases page of https://github.com/DYeicob/naranjos-recetas download these files from the release marked **Latest**:

| File | What it is |
|---|---|
| `naranjos-0.1-x86_64.iso` | The system image (about 2 GB) |
| `naranjos-0.1-x86_64.iso.sha256` | Its checksum |
| `naranjos-0.1-x86_64.iso.sha256.asc` | The signature of that checksum |
| `naranjos-0.1-x86_64.paquetes.tsv` | The list of packages with their licences (optional) |

In the folder where you saved them, check that the download is not damaged:

    sha256sum -c naranjos-0.1-x86_64.iso.sha256

It must say `OK`. Then check that the checksum is signed by NaranjOS:

    curl -fsSL "https://keyserver.ubuntu.com/pks/lookup?op=get&search=0x24D20F18D4A51E6B5222A5A2FCCC1B88ED9963AD" | gpg --import
    gpg --fingerprint 24D20F18D4A51E6B5222A5A2FCCC1B88ED9963AD
    gpg --verify naranjos-0.1-x86_64.iso.sha256.asc

The NaranjOS key fingerprint is `24D2 0F18 D4A5 1E6B 5222 A5A2 FCCC 1B88 ED99 63AD`. If it is different, or the check fails, **do not use that image**. The key comes from a keyserver (a different place from where the ISO is hosted) so that a tampered Release cannot ship its own key as well; the same key is on `keys.openpgp.org` and in the repository (`claves/naranjos-packager.asc`), but always compare the fingerprint.

### 2.3 Write the USB stick

Pick the right device: it is erased completely.

- **Linux:** find the stick with `lsblk` and write the image with the command below (replace `sdX` with your stick, no number).
- **Windows:** Rufus (https://rufus.ie) in **DD mode**.

```
sudo dd if=naranjos-0.1-x86_64.iso of=/dev/sdX bs=4M status=progress conv=fsync
```

### 2.4 Boot and try it

Boot the PC from the USB stick (usually F12, F9, F11 or Esc right at power-on) and choose **"Probar NaranjOS"** (Try NaranjOS). It is a live session: it runs from memory and **nothing is saved**. Use it to check that your keyboard, WiFi and screen work before installing.

**If your computer has Secure Boot on**, the first time a blue screen appears, in English, with "Verification failed: (0x1A) Security Violation". It is not an error: the computer is asking you to trust the NaranjOS key. Do this, in order:

1. Press **Enter** on that screen.
2. When it says "Press any key to perform MOK management", press a key right away (you have about 10 seconds).
3. Choose "Enroll key from disk", then the NaranjOS drive (the USB stick) and the file `NARANJOS-MOK.der`.
4. Choose "Continue", "Yes" and "Reboot".

You only do this once. If you would rather not enrol the key, turn Secure Boot off in the BIOS.

When it starts, a window offers two options: **install NaranjOS** on the computer or **try it first** (the "First steps"). If you close it, you can install later with Super + Space → "Instalar NaranjOS".

### 2.5 Install

In the live session press **Super + Space** and choose **"Instalar NaranjOS"** (Install NaranjOS).

- You can install on **the whole disk** or in **the free space** of a disk, next to Windows or another Linux.
- The system is **encrypted** (LUKS2) and uses **Btrfs**, which is what makes system snapshots possible.
- The installer is in 17 languages and warns you before erasing anything: you must type `SI`.
- With Secure Boot, the installer creates a **key of your own** for your computer (MOK). On the first boot the computer may ask you to confirm it: follow the on-screen instructions.
- Copying the system to disk takes a few minutes (under two in a test virtual machine).

### 2.6 If you already have Windows or another Linux

- **Windows with BitLocker** (on by default on many Windows 11 laptops): save your recovery key first at https://aka.ms/myrecoverykey. NaranjOS does not touch that disk, but when the boot setup changes Windows may ask for the key the first time you start it.
- **Making room:** shrink the volume from Windows ("Disk Management"). Linux cannot shrink a BitLocker disk.
- **The boot menu** of NaranjOS lists NaranjOS, Windows and Ubuntu if it finds them, whichever disk they are on. Other distributions (Debian, Fedora…) are not in that menu: start them from your computer's boot menu (F12, F11 or Esc).

### 2.7 Uninstalling NaranjOS

If NaranjOS is installed **next to Windows** (in the disk's free space), you remove it from Windows without touching anything else. First, **save your files** to another disk (section 17): deleting the partitions loses everything on NaranjOS, including `/home`.

1. Start Windows and open **Disk Management** (right-click Start).
2. Find the two NaranjOS partitions at the end of the disk: a **1 GB** one and a **large** one, both **without a drive letter** and with a file system Windows does not recognise. Tell them apart by size; **do not delete** the Windows one (with the letter C:), the EFI partition or Windows' recovery partition.
3. Right-click each → **Delete Volume**. Afterwards, if you want that space for Windows, right-click your C: drive → **Extend Volume**.
4. Windows keeps booting as always: NaranjOS only wrote to its own `EFI/naranjos` folder on the EFI partition and never touched Windows' boot. Whatever remains of NaranjOS in the computer's boot menu is harmless; if it bothers you, from a Linux system `sudo efibootmgr` lists the entries and `sudo efibootmgr -B -b 000N` removes one (replace `000N` with the number of the "NaranjOS" entry).

If you installed NaranjOS on a **whole disk**, just format it (from Windows, from another Linux, or with the installer of whatever you want to put there).

> **Not tested in depth.** This procedure comes from reading how NaranjOS installs (which partitions it creates and where it writes the boot files), not from uninstalling on a real computer. If you do it, tell us how it went.

### 2.8 After installing: update

The ISO image is rebuilt only for new versions of the system, so the one you downloaded may be older than what this manual describes. You do not have to reinstall to get what is new: it arrives with one command.

1. Connect to the internet (section 12).
2. `zumo actualiza`. It updates the system, the desktop and the manual, and takes a system snapshot first (section 10.2).
3. Restart if it asks you to.

Some programs **are not in the image** and are installed when you need them: `zumo instala naranjos-impresion` (printers, section 15.1), `ntfs-3g` (Windows disks, 16.3), `rsync` and `restic` (backups, section 17).

## 3. First steps

1. At the login screen type your user name and password. (If it does not appear, log in at the console and type `start-hyprland`.)
2. The desktop opens.
3. **Super + Enter** opens a terminal; **Super + Space** opens the NaranjOS menu (type to search for applications and settings).
4. Connect to the internet: click the network icon in the bar and choose your WiFi (section 12).
5. Update the system: `zumo actualiza`. Before it starts it takes a system snapshot, in case something fails.
6. Install what you need, e.g. `zumo instala firefox` (section 8).
7. To leave: **Super + Escape** and "Log out".

> **A five-minute tour:** open a terminal (Super + Enter) and type `naranjos`. A menu with everything appears: appearance, network, security, snapshots, applications… It is the best way to look around.

> **Want to talk to your computer?** Press **Super + A**: it is Savia, the NaranjOS voice assistant, local and with no cloud (section 15.3). The first time it asks before downloading its models.

### 3.1 If you come from Windows or macOS

**What you will notice on day one.** The **Super** key is the Windows key (Cmd on a Mac) and **Super + Space** opens the menu. Windows are tiled; **Super + K** shows all the shortcuts. Programs are not downloaded from websites: you install them with `zumo instala` or with **Super + Shift + A** (section 8). And the system is updated with a single command, `zumo actualiza`.

**Equivalents.** Almost everything has a program, free and with no account (more in 8.6):

| On Windows or macOS | On NaranjOS |
|---|---|
| Word, Excel, PowerPoint | LibreOffice (Writer, Calc, Impress); ONLYOFFICE if you need more compatibility |
| Edge, Chrome, Safari | Firefox (Super + B) |
| File Explorer, Finder | Thunar (Super + E) |
| Photoshop | GIMP (retouching) or Krita (painting) |
| Illustrator | Inkscape |
| Premiere, Final Cut | Kdenlive |
| Outlook, Mail | Thunderbird, from Flathub (`zumo busca thunderbird`) |
| Browser password manager | KeePassXC (`naranjos-contrasenas`) |
| Windows Defender | NaranjOS peel (section 11.1), built in |
| System Restore, Time Machine | System snapshots (section 10.2) and restic backups (section 17) |

**Bringing your things over.**
- **Files:** from an external disk or USB stick (section 16.2 says which formats it understands), from the Windows partition if you dual-boot (section 16.3: shut Windows down with Shift + Shut down), or over the network with **LocalSend** or `naranjos-sincroniza` (section 21).
- **Browser bookmarks, history and passwords:** Firefox can import them from other browsers (in its Settings, “Import data”). If you used a password manager, export to CSV and open it in KeePassXC; **delete the CSV afterwards**, because it holds your passwords in plain text.
- **Cloud services** (OneDrive, Google Drive, iCloud): use them from the browser. NaranjOS does not ship their desktop programs.

**What I cannot promise.** Adobe Creative Cloud and the desktop version of Microsoft Office do not exist for Linux (Microsoft 365 and Google Docs work in the browser). Games with system-level anti-cheat usually do not work (section 18). **AutoFirma and the Spanish digital certificate, and the proprietary programs of banks or companies**, have not been tested: if you depend on them, keep Windows in a dual boot (section 2.6) or in a virtual machine (section 18.5).

**A prudent path.** Try the live session first (section 2.4) without installing anything. Then install it next to Windows, use NaranjOS for a week or two and go back to Windows only for what does not work for you. When you no longer need it, uninstalling is section 2.7.


### 3.2 Your first ten minutes

If this is your first time on Linux, do it in this order:

1. **Super + Shift + H** opens "First steps" (you can also find it with Super + Space by typing "first"). It is a terminal assistant: install a browser, use nano, connect to the internet, install programs and see the shortcuts.
2. **Connect to the internet:** network icon in the top bar (section 12).
3. **Install a browser:** NaranjOS does not ship one inside the image; it is downloaded from Flathub, the Linux app store. Press **Super + B**: if Firefox is missing, NaranjOS installs it right then (internet needed) and opens it when done.
4. **Minimise a window:** **Super + M**. To bring it back, **Super + Shift + M** (or the dock, section 7.3). **Super + W** closes it.
5. **Install a program:** `zumo instala name`. If you mistype a command, the terminal suggests `zumo busca` and `zumo instala`. The **nano** editor comes installed (section 8.7).
6. **Prefer a classic desktop?** "Desktop mode" makes windows floating, as in Windows, and puts the dock at the bottom. Turn it on and off in "First steps" or with `naranjos disposicion escritorio activa` / `apaga`.
7. **A window looks cut off or too small?** NaranjOS menus open at 70 % of your screen width and 75 % of its height. To change the text size or the scale of a screen use Super + Ctrl + P (`naranjos pantalla`). Super + F makes a window fill the screen.
8. **Want to try the assistant?** **Super + A** opens the voice assistant: you type and it answers, all on your computer. The first time it asks before downloading its models (section 15.3).

## 4. Keyboard shortcuts

You can see them at any time with **Super + K**.

### 4.1 Applications and tools

| Shortcut | What it does |
|---|---|
| Super + Enter | Terminal (foot) |
| Super + Space | NaranjOS menu: applications, settings, themes… (type to search) |
| Super + Alt + Space | Applications only |
| Super + B | Browser (Firefox) |
| Super + E | Files (Thunar) |
| Super + K | Shortcut list |
| Super + H | This manual |
| Super + A | Savia, the local voice assistant: type or talk; nothing leaves your computer (`naranjos-asistente --help`) |
| Super + Shift + H | First steps (browser, nano, internet, shortcuts) |
| Super + Shift + A | Recommended apps (and install others) |
| Super + V | Clipboard history |
| Super + . | Emojis |
| Super + Ctrl + O | Copy the text of an area of the screen |
| Super + Ctrl + D | Dictate (press again: types what you said) |
| Super + Ctrl + R | New reminder |
| Super + Ctrl + Q | Read a QR code from the screen |
| Super + Ctrl + C | Keep awake (on / off) |
| Super + Ctrl + N | Night light |
| Super + Alt + K | tmux shortcuts |

### 4.2 Windows

| Shortcut | What it does |
|---|---|
| Super + W | Close the window |
| Super + F | Full screen |
| Super + Shift + F | Maximise (keeps the bar visible) |
| Super + T | Floating or tiled window |
| Super + J | Change the split (horizontal / vertical) |
| Super + P | Pseudo-tiling |
| Super + M | Minimise · Super + Shift + M: bring back a minimised one |
| Super + arrows | Move focus between windows |
| Super + Shift + arrows | Move the window |
| Super + left click | Drag the window |
| Super + right click | Resize the window |
| Super + Alt + Home | Save the size of the windows · Super + Home: restore it |
| Super + Shift + Ctrl + ← → | Send the window to another screen |

### 4.3 Workspaces

| Shortcut | What it does |
|---|---|
| Super + 1 … 0 | Go to workspace 1 … 10 |
| Super + Shift + 1 … 0 | Send the window to another workspace |
| Super + mouse wheel | Next / previous workspace |
| Touchpad, 3 fingers ← → | Next / previous workspace |
| Super + S | Show / hide the drawer |
| Super + Alt + S | Put the window in the drawer |

### 4.4 Screenshots and recordings

| Shortcut | What it does |
|---|---|
| Print or Super + Shift + S | Capture an area |
| Shift + Print | Capture the whole screen |
| Alt + Print | Record an area (again: stop) |
| Alt + Shift + Print | Record the whole screen |
| Super + Ctrl + M | Record the camera · Ctrl + Alt + M: the camera on top of everything |

### 4.5 Quick menus

| Shortcut | What it does |
|---|---|
| Super + Ctrl + W | WiFi menu |
| Super + Ctrl + B | Bluetooth menu |
| Super + Ctrl + A | Sound mixer |
| Super + Ctrl + 1…5 | Panels: network · Bluetooth · sound · power · notifications |
| Super + Ctrl + S | Security (naranjos-peel) |
| Super + Ctrl + V | Connect / disconnect the VPN |
| Super + Ctrl + U | Allow a blocked USB device |
| Super + Ctrl + I | Language |
| Super + Ctrl + E | Power (charger / battery) |
| Super + Ctrl + P | Screen, text size and bar |
| Super + Ctrl + T | Change the citrus theme |
| Super + Ctrl + Shift + T | Light / dark mode |
| Super + Ctrl + Space | Another wallpaper |
| Super + Ctrl + Shift + Space | Choose a wallpaper with preview |
| Super + Alt + A | Appearance (theme and wallpaper with preview, transparency, corners…) |
| Super + Ctrl + L | Layout: tiling → scrolling → floating (Super + Alt + L: the other way) |
| Super + Alt + D | Dock: show / hide |
| Super + Ctrl + Alt + E | World clock |
| Super + Shift + B | Show / hide the bar |

### 4.6 Notifications

| Shortcut | What it does |
|---|---|
| Super + , | Last notification · with Ctrl: its actions · with Alt: dismiss it · with Ctrl + Alt: do not disturb |
| Super + Shift + Alt + , | See the last ten notifications |

### 4.7 System

| Shortcut | What it does |
|---|---|
| Super + L | Lock |
| Super + Escape | System menu: lock, log out, suspend, restart, shut down |
| Super + Shift + Escape | Leave Hyprland immediately |
| Super + Shift + R | Reload the desktop |
| Fn + brightness / volume keys | Brightness, volume and mute (also with the screen locked) |
| Ctrl + brightness keys | Keyboard light |
| Both Shift keys together | Caps Lock |

## 5. The desktop under the hood

NaranjOS uses **Hyprland**, a tiling window manager: windows share the screen by themselves, without overlapping. If you prefer floating windows like a classic desktop, there is a **desktop mode** (menu → Appearance) with a dock.

| Piece | Program | Configuration |
|---|---|---|
| Windows and shortcuts | Hyprland | `~/.config/hypr/hyprland.lua` |
| Top bar | Waybar | `~/.config/waybar/config.jsonc` and `style.css` |
| GTK app look | GTK 3 | `~/.config/gtk-3.0/settings.ini` |
| Wallpaper | hyprpaper | `~/.config/hypr/hyprpaper.conf` |
| Lock screen | hyprlock | `~/.config/hypr/hyprlock.conf` |
| Idle behaviour | hypridle | `~/.config/hypr/hypridle.conf` |
| Notifications | mako | `~/.config/mako/config` |
| Launcher | fuzzel | `~/.config/fuzzel/fuzzel.ini` |
| Terminal | foot | `~/.config/foot/foot.ini` |
| Shell | zsh | `~/.zshrc` |

The NaranjOS base is in `/usr/share/naranjos/hypr/naranjos.lua` and is updated with the system. **Do not edit it**: put your changes in `~/.config/hypr/hyprland.lua`, below the `require(...)` line. What you write there takes precedence over the base.

Your personal folders (Downloads, Documents, Pictures, Music and Videos) are created automatically on login, named in your language. They are listed in `~/.config/user-dirs.dirs`.

**If you break something:** `naranjos-config-usuario --forzar` puts the original NaranjOS configuration back (it keeps yours with the extension `.anterior`), and `naranjos-restablece barra` (or `todo`) resets only the bar or everything.

### Workspaces per monitor

With several monitors, `naranjos-escritorios separados` gives each one its own workspaces and lets it keep them: Super + 1…0 goes to the ones of the monitor you are on (the first monitor NaranjOS knows uses 1-10, the second 11-20…). Each monitor is recognised by its model and serial number, so if you unplug it or change their order none of them loses its workspaces; the workspaces of an unplugged monitor move to another one and come back by themselves when it is reconnected. `naranjos-escritorios estado` shows the split, `olvida` deletes it and `compartidos` puts it back as it was.

### Windows that remember where they were (optional)

By default, each new window opens on the workspace you are on. If you would rather have each application go back to the workspace where you left it, turn it on with `naranjos-ventanas activa`. `naranjos-ventanas apaga` turns it off, `naranjos-ventanas lista` shows what it remembers and `naranjos-ventanas olvida` starts afresh. Dialogs and the system's own windows are never pinned to a workspace.

## 6. The top bar

From left to right:

- **NaranjOS**: opens the menu.
- **Workspaces 1–5**: the active one is orange; click one to go to it.
- **Active window**: its title.
- **Clock**, in the centre: click it for the full date; hover for the calendar.
- **Shield**: security. Orange = all good; yellow = something to check; red = firewall off or VPN down. With the VPN connected a padlock appears. Right click: connect or disconnect the VPN.
- **Bluetooth**, **volume** (wheel: up or down; click: mixer; right click: mute), **network** (click: WiFi menu), **brightness** (wheel).
- **Battery**, **processor** and **memory**.
- **Power button**: the system menu.

Depending on what you enable, these also show: music (click: pause; wheel: next or previous), microphone, keyboard layout, NaranjOS news, world clock, the weather, the sea, the captive-portal notice and remote sessions.

Super + Shift + B hides or shows it. Its position, transparency and size are changed with Super + Ctrl + P.

## 7. Appearance: themes, wallpapers and windows

**Super + Alt + A** (or `naranjos apariencia`) brings it all together: theme and wallpaper with preview, light or dark mode, font, text size, bar, opaque, transparent or glass windows, corners, animations and the lock screen.

### 7.1 Citrus themes

There are seven: **orange** (naranja), **lemon** (limón), **lime** (lima), **grapefruit** (pomelo), **blood orange** (sanguina), **orange blossom** (azahar) and **breeze** (brisa), each in dark and light. A theme changes at once the window borders, the bar, the launcher, the notifications, the terminal, the lock screen, GTK apps, the Neovim editor, btop, the wallpaper and the colour of the fruit in the logo on the bar and the lock screen (the boot logo stays orange: it is the NaranjOS brand).

| Command | What it does |
|---|---|
| `naranjos-tema` | Current theme and list |
| `naranjos-tema pon lima` | Change theme |
| `naranjos-tema siguiente` | Go to the next one |
| `naranjos-tema menu` | Choose it from a menu (Super + Ctrl + T) |
| `naranjos-tema modo claro` / `oscuro` | The same citrus in light or dark (Super + Ctrl + Shift + T) |
| `naranjos-tema fondo` | Another wallpaper of the theme (Super + Ctrl + Space) |
| `naranjos-tema crea "My theme" 8a2be2` | A theme of your own from one colour (dark and light) |
| `naranjos-tema vscode` | The NaranjOS themes in VS Code / VSCodium |
| `naranjos-tema flatpak` | The theme inside your Flatpak applications |
| `naranjos-tema revisa` | Which of your files in `~/.config` do not follow the theme |

Your own themes are saved in `~/.local/share/naranjos/temas`.

### 7.2 Wallpapers

The wallpapers are in `/usr/share/backgrounds/naranjos/`: sixteen designs (the first seven in the version of every citrus) plus one for the lock screen. The last nine were made with Gemini (Nano Banana) and are the same in every theme.

| File | Wallpaper |
|---|---|
| `naranjos-01` | Brushstroke (default) |
| `naranjos-02` | Orbit |
| `naranjos-03` | Segment |
| `naranjos-04` | Wave |
| `naranjos-05` | Ink |
| `naranjos-06` | Topographic |
| `naranjos-07` | Orchard |
| `naranjos-08` | Silk |
| `naranjos-09` | Orchard at sunset |
| `naranjos-10` | Sailboat at sunset |
| `naranjos-11` | Crystal |
| `naranjos-12` | Mountains |
| `naranjos-13` | Dunes |
| `naranjos-14` | City at night |
| `naranjos-15` | Cosmos |
| `naranjos-16` | Orange blossom (light) |
| `naranjos-bloqueo` | Lock screen |

**Changing the wallpaper:**

- **Pick one with a preview:** Super + Ctrl + Shift + Space, or `naranjos fondo`, or Appearance (Super + Alt + A). A gallery with thumbnails opens; the current one has a dot.
- **Next one:** Super + Ctrl + Space (`naranjos-tema fondo`). **A random one:** `naranjos-tema fondo aleatorio`.
- **Your own:** copy an image (jpg, png or webp) to `~/.local/share/naranjos/fondos/` and it will show up in the gallery. Or set it directly with `naranjos-tema fondo pon /path/image.jpg`.
- When you change the citrus theme the same design stays, in the colours of the new theme.

`naranjos-fondo` is the program that sets it and sets it again if it crashes; on a virtual machine without 3D graphics it uses an alternative by itself. The moving desktop wallpaper that used to exist was removed: what is animated now is the **screensaver** (section 13.3).

### 7.3 Layout, dock and desktop mode

- **Layout** (Super + Ctrl + L): each workspace can be tiling, scrolling or floating.
- **Desktop mode** (menu → Appearance, or "First steps"): everything floating and with a dock, like a classic desktop. Turn it off with `naranjos disposicion escritorio apaga`.
- **Dock** (Super + Alt + D): pinned apps, open apps and the menu. Right click an icon to pin it. Super + M minimises; Super + Shift + M brings a minimised window back.
- **Title bars** on floating windows: `naranjos-barras`.

### 7.4 Screen, font and night light

- **Screen** (Super + Ctrl + P): text size, the scale of each monitor, and the position and transparency of the bar. `naranjos-pantalla espejo` mirrors the screen.
- **Font:** `naranjos-pantalla fuente "Name"`.
- **Night light:** Super + Ctrl + N.
- The brightness of external monitors is controlled over DDC/CI with the same keys.

**Projector or second monitor.** Plug it in by HDMI, DisplayPort or USB-C: Hyprland detects it by itself. For a talk, `naranjos-pantalla espejo` shows the same on both screens; to work, Super + Ctrl + P lets you adjust the scale and position of each one. With several monitors, each can have its own desktops (`naranjos-escritorios separados`, section 5). If the picture looks the wrong size, change that monitor's scale in Super + Ctrl + P. *Not tested on a real PC with a projector.*

**If a screen on HDMI is not detected.** On laptops with two graphics cards (Intel and NVIDIA) the HDMI port is usually wired to the NVIDIA one. On the author's laptop, a monitor on HDMI was never detected and it is still waiting to be tried with another screen. To look for the cause: `naranjos hdmi` saves a report (graphics cards, video ports, what the kernel says and its messages) and copies it to the clipboard; `naranjos hdmi vigila` listens for 30 seconds while you plug and unplug the cable; and `naranjos hdmi detecta` makes the kernel look at the ports again. The report only holds data about the computer and its video ports: no files, no keys.

### 7.5 Accessibility

NaranjOS is not yet designed for every need. This is what exists today, stated plainly:

- **Bigger text:** `naranjos-pantalla texto 1.25` (from 0.8 to 2; 1 is normal) enlarges the text across the desktop. Also in Super + Ctrl + P.
- **A very small or very large screen:** `naranjos-pantalla escala 1.5` changes a monitor's scale (1, 1.25, 1.5, 2…).
- **Font:** `naranjos-pantalla fuente "Name"` changes the font of the terminal, the launcher and the bar.
- **Contrast and colours:** there are dark and light themes (section 7.1). `naranjos-tema modo claro` (Super + Ctrl + Shift + T) switches to the light version of your theme, which helps anyone who reads better on a light background. Super + Ctrl + N turns on the night light.
- **Less motion:** `naranjos-apariencia animaciones no` removes the window animations.
- **Typing without a keyboard:** dictation (Super + Ctrl + D) types what you say, all on your own computer (section 15).

**What NaranjOS does not have yet:** a screen reader, a magnifier, an on-screen keyboard or a cursor-size setting. If you need them every day, tell the project at https://github.com/DYeicob/naranjos-recetas/issues: it is one of the things most worth adding.

## 8. Installing programs

There are three places programs come from in NaranjOS, and **zumo joins them all in a single command**:

| Source | What it is for |
|---|---|
| **NaranjOS repository** | Terminal tools, libraries, the system, free programs compiled in-house |
| **Flathub** | Applications with a window of all kinds: Firefox, LibreOffice, GIMP, Spotify, Discord, Steam, VS Code… |
| **A file you downloaded** | `.deb`, `.AppImage`, `.flatpakref` or `.pkg.tar.zst` |

### 8.1 The easy way: `zumo instala`

    zumo instala firefox

zumo looks in the NaranjOS repository first. If it is not there, it looks on Flathub and, if there are several options, shows them numbered and lets you choose:

    “vscode” is not in the NaranjOS repository. Looking for it on Flathub…
    Which one should I install? (1-3, Enter = none)

You can give several names at once: `zumo instala git neovim gimp`. Flathub applications are installed in your user account (no password needed) and show up in the launcher the next time you log in; until then you can open them with `flatpak run <id>`.

To search without installing: `zumo busca editor` (searches NaranjOS and Flathub). To remove: `zumo quita <name>`, which knows whether it is a package, a Flathub app or an AppImage.

### 8.2 With clicks: recommended apps

**Super + Shift + A** (or `naranjos-apps`) opens a list of recommended applications: Obsidian, LibreOffice, ONLYOFFICE, Kdenlive, OBS Studio, GIMP, Inkscape, Krita, VLC, Signal, KeePassXC, Telegram, Discord, Spotify, Steam, Lutris, Heroic, RetroArch, GNOME Boxes, VS Code, VSCodium, Wireshark, Chromium and more. A filled circle (●) marks the ones already installed; choosing an installed one removes it.

The first entry in the list is **"Search for another app…"**: you type the name and zumo looks for it (in NaranjOS and on Flathub) and installs it.

### 8.3 With a double click: files you download

If you download an installer from a website there is no need to open the terminal:

- **Double click** a `.deb`, an `.AppImage` or a `.flatpakref` and an "Install apps" window opens that installs it with zumo.
- Or open **"Install apps"** from the menu, type the name of the program (or the path of the file) and that is it.
- Or, in the terminal: `zumo instala ~/Downloads/the-file.deb`.

What zumo does with each kind of file:

| File | What happens |
|---|---|
| `.deb` (Debian, Ubuntu) | zumo **turns it into a NaranjOS package** and installs it; it is removed with `zumo quita`. It warns you if libraries are missing |
| `.AppImage` | Saved in `~/Aplicaciones` and added to the launcher. Removed with `zumo quita` |
| `.flatpakref` or `.flatpak` | Installed with Flatpak |
| `.pkg.tar.zst` | Installed as a NaranjOS package |
| `.rpm`, `.tar.gz`, `.zip` | Not direct installers: zumo tells you what to do (check whether it is in the repository or on Flathub, or whether it ships a `.deb` or an `.AppImage`) |

> **About `.deb` files.** NaranjOS is not Debian: zumo extracts the files of the `.deb` and packages them again, but it **does not run their install scripts, does not install their programs with setuid and does not resolve dependencies for you**. Many programs (VS Code, Chrome, Discord…) work fine this way; if one asks for a missing library, zumo names it and you can look for it with `zumo busca`. Only install `.deb` files from sources you trust: this is software that has not gone through NaranjOS.

> **A real example: VS Code.** Microsoft's `.deb` is installed with `zumo instala ~/Downloads/code_….deb`. If you would rather not depend on a `.deb`, there is a Flathub version (`zumo instala vscode`) and a free one without telemetry, VSCodium. VS Code is proprietary software: NaranjOS does not include it in its repository.

### 8.4 Flatpak and Flathub

Flathub is already configured. If you prefer the Flatpak command, it works too:

| Command | What it does |
|---|---|
| `flatpak search <text>` | Search for applications |
| `flatpak install flathub <id>` | Install (e.g. `org.mozilla.firefox`) |
| `flatpak update` | Update all of them |
| `flatpak uninstall <id>` | Remove |
| `flatpak list --app` | See the installed ones |

Flatpak apps run isolated from the rest of the system. `naranjos-tema flatpak` applies the NaranjOS theme to them. To share your screen (Meet, Discord…) the app lets you choose: click the screen you want to share (an orange frame appears).

### 8.5 Applications NaranjOS installs the first time you open them

Some tools (free and without an account) are downloaded from Flathub the first time you open them: `naranjos-extra pdf` (sign and write on PDFs with Xournal++), `naranjos-extra disco` (disk map) and `naranjos-extra juegos` (RetroArch); `naranjos-contrasenas` (KeePassXC); `naranjos-apps juegos` (Steam, RetroArch, Lutris and Heroic). Web apps (`naranjos-webapp crea "WhatsApp" https://web.whatsapp.com`) give a website its own window; there are also shortcuts to services (Microsoft 365, Slack…) in the menu → Utilities.

### 8.6 Which program for what

NaranjOS ships the basics and leaves the rest to you: everything in this table is free and needs no account, and appears in the recommended apps list (Super + Shift + A) or with `zumo instala <name>`.

| I want to… | Program |
|---|---|
| Browse the web | **Firefox** (Super + B; `flatpak install flathub org.mozilla.firefox` if missing). It also opens PDFs |
| Write documents, spreadsheets and presentations | **LibreOffice**; for the best compatibility with Microsoft Office, try **ONLYOFFICE** |
| Fill in and sign a PDF | **Xournal++** (`naranjos-extra pdf`) |
| Take notes | **Obsidian** or **Apostrophe** (Markdown) |
| Simple presentations | `naranjos-diapos talk.md` (Markdown to slides) |
| Files | **Thunar** (Super + E) |
| Watch video and listen to music | **VLC** or **mpv**; for streaming music, Spotify from Flathub |
| Edit video | **Kdenlive** |
| Record the screen or stream live | **OBS Studio**; for quick recordings, Alt + Print (an area) or Alt + Shift + Print (the whole screen) |
| Retouch photos | **GIMP** |
| Draw | **Inkscape** (vector) and **Krita** (digital painting) |
| Passwords | **KeePassXC** (`naranjos-contrasenas`) |
| Chat | **Signal**, **Telegram**, **Discord** |
| Send files to your phone | **LocalSend** |
| Program | **VS Code** or **VSCodium**; in the terminal, **Neovim** (section 20) |
| Virtual machines | **GNOME Boxes** |
| Play | **Steam**, **Lutris**, **Heroic**, **RetroArch** (section 18) |

Flathub programs install in your user account and update with `zumo actualiza`.

### 8.7 Editing text: nano

**nano** is a simple terminal text editor, and it comes installed. If you ever lack it: `zumo instala nano`.

    nano notes.txt

| Keys | What they do |
|---|---|
| Ctrl + O, Enter | Save |
| Ctrl + X | Quit (it asks if there are unsaved changes) |
| Ctrl + W | Search |
| Ctrl + K | Cut the line |
| Ctrl + U | Paste |
| Ctrl + G | Full help |

At the bottom, nano always shows its shortcuts; the `^` sign means Ctrl. Settings live in `/etc/nanorc` (everyone) and `~/.nanorc` (yours). To change system files put `sudo` in front: `sudo nano /etc/hosts`. If you prefer a more powerful editor, NaranjOS also ships Neovim (section 20).

### 8.8 Step-by-step examples

- **Install Firefox:** Super + B (or "First steps" → 1). Internet needed.
- **Install nano, GIMP or VLC:** open a terminal (Super + Enter) and type `zumo instala gimp`. If there are several options, pick a number.
- **Look for a program without knowing its name:** `zumo busca photo editor`.
- **Remove it:** `zumo quita gimp`.

## 9. zumo: the package manager

**zumo** is the NaranjOS package manager. Inside it uses the pacman engine, so it is fast and checks the signatures of everything it installs. Every command also has an English name (`install`, `remove`, `update`…).

### 9.1 Command reference

| Command | What it does |
|---|---|
| `zumo instala <something…>` | Installs from the repository, from Flathub or a file (`install`, `i`) |
| `zumo quita <something…>` | Uninstalls (and whatever is no longer needed) (`remove`, `rm`) |
| `zumo actualiza` | Updates the whole system and the Flathub apps (`update`, `up`) |
| `zumo limpia` | Removes orphans and empties the old cache (`clean`) |
| `zumo busca <text>` | Searches NaranjOS and Flathub (`search`, `s`) |
| `zumo info <package>` | Information about a package |
| `zumo lista` | Installed packages (`list`, `ls`) |
| `zumo archivos <package>` | Files a package installed (`files`) |
| `zumo de <file>` | Which package installed a file (`owns`) |
| `zumo huerfanos` | Dependencies nobody uses any more (`orphans`) |
| `zumo licencia <package>` | Licence of a package (`license`) |
| `zumo fuentes <package>` | Downloads its source code: recipe, patches and original (`source`) |
| `zumo local <file>` | Installs a `.pkg.tar.zst` (`install-file`) |
| `zumo exprime <recipe>` | For package builders: builds, signs and adds to the repository (`build`) |
| `zumo ayuda` / `zumo version` | Help / version of zumo and pacman |

### 9.2 How the repository is organised

The NaranjOS repository is called `naranjos-core` and is published on GitHub (next to the sources of everything it contains). It is configured in `/etc/pacman.conf`: packages must be signed with the NaranjOS key (`SigLevel = Required`), except local files you install yourself.

### 9.3 Making your own packages

A recipe is a `PKGBUILD` file (the makepkg format). NaranjOS's recipes are at https://github.com/DYeicob/naranjos-recetas. To build one: clone it into `~/naranjos-recetas` and run `zumo exprime -i <recipe>` (builds, signs, adds to the local repository and installs it). The full licence text of every package is in `LICENCIAS.md`.

## 10. Updating and going back

### 10.1 Updating

    zumo actualiza

It updates the whole system and the Flathub apps. Before starting it takes a **system snapshot** and checks that there is enough space left. If the kernel, GRUB or shim changes, the boot menu is rebuilt by itself. `naranjos actualiza` does the same with a different look. The bar tells you when there is NaranjOS news.

### 10.2 System snapshots

Snapshots are Btrfs snapshots: they keep how the system root was (with `/boot` and `/etc`) and take very little space. They do **not** include `/home` (your files), the logs or the package cache.

| Command | What it does |
|---|---|
| `fotos` | Status |
| `sudo fotos lista` | The snapshots there are |
| `sudo fotos crea "reason"` | Takes a snapshot now |
| `sudo fotos borra <n>` | Deletes snapshots |
| `sudo fotos vuelve <n>` | Goes back to snapshot n (on reboot; it first saves a snapshot of how it was) |

The last five automatic snapshots are kept; the ones you take yourself are never deleted automatically.

**If an update breaks something:** reboot, open "Fotos de NaranjOS" (NaranjOS snapshots) in the boot menu, choose the previous snapshot and boot it as it is: nothing is touched. If the system works well like that, `sudo fotos vuelve <n>` makes it the real system.

### 10.3 New versions, resetting and starting over

**You do not have to reinstall to get a new version.** `zumo actualiza` keeps everything up to date: the kernel, the desktop, the tools and the Flathub apps. The ISO image is only rebuilt when a new version comes out, for people installing from scratch; anyone who already has NaranjOS gets everything through zumo, always with a system snapshot first (section 10.2).

To leave NaranjOS as freshly installed:

| Command | What it does |
|---|---|
| `sudo naranjos-fabrica` | Lets you choose from a menu |
| `sudo naranjos-fabrica sistema` | The **system** goes back to how it was when installed; your users and your files (`/home`) stay |
| `sudo naranjos-fabrica nuevo-dueno` | **Everything** as freshly installed and **with nothing of yours**, to sell or give the computer away: the new owner creates their user and disk password when switching on |

`nuevo-dueno` **deletes your files**: make a backup first (section 17). Neither works in the live session or when booted from a system snapshot.

## 11. Security

### 11.1 NaranjOS peel

`naranjos-peel` is the security centre (**Super + Ctrl + S** or the shield in the bar). Out of the box it includes:

- A **firewall** with all incoming traffic closed.
- An **antivirus** (ClamAV) that watches your downloads.
- A daily **rootkit detector** and a system integrity check.
- **USB protection**: unknown devices do not work until you allow them with **Super + Ctrl + U**; NaranjOS remembers them.
- **Encrypted DNS** (Cloudflare, with Quad9 as a fallback), **random MAC** on WiFi and a **hardened kernel**.
- **AppArmor** and security notices.

| Command | What it does |
|---|---|
| `naranjos-peel` | Status of everything |
| `naranjos-peel abre 22/tcp` | Open an incoming port |
| `naranjos-peel cierra 22/tcp` | Close it |
| `naranjos-peel portal` | Hotel or train WiFi with a login page (`portal fin` when done) |
| `naranjos-peel antivirus` | Antivirus status (`analiza`, `cuarentena`…) |
| `naranjos-peel auditoria` | Full audit with Lynis |

Full guide: `less /usr/share/doc/naranjos/en/peel.md`. If the antivirus flags something you know is safe: `naranjos-peel antivirus cuarentena` (list), `… restaura <name>`, `… vacia`.

### 11.2 Free VPN with a kill switch

NaranjOS ships its own VPN on WireGuard, with a **kill switch**: while it is connected, if the tunnel drops nothing goes out to the Internet. To get it free with Proton VPN (0 €, no card):

1. Create a free account at https://account.protonvpn.com
2. Downloads → WireGuard configuration → platform "GNU/Linux" → a free server → Create, and download the `.conf`.
3. `naranjos-peel vpn importa ~/Downloads/<file>.conf proton`
4. **Super + Ctrl + V** (or `naranjos-peel vpn conecta`) connects and disconnects.

Any WireGuard file works (from another provider or from your router). `naranjos-peel vpn arranque si` connects it by itself at start-up.

### 11.3 Passwords, keys and fingerprint

- **Passwords:** `naranjos-contrasenas` opens KeePassXC (an encrypted database on your disk, no accounts; the first time it installs it).
- **FIDO2 security key:** `naranjos-llave registra` and `sudo naranjos-llave activa` to use it for `sudo` and the lock screen.
- **Fingerprint** (if your computer has a reader): `naranjos-huella guarda` and `sudo naranjos-huella activa`.
- **Tailscale:** `naranjos-tailscale activa` joins your computers in a private network (free).

### 11.4 Encrypted disk and Secure Boot

The installed system is encrypted with LUKS2: the disk password is asked for at boot. With Secure Boot, NaranjOS boots through the *shim* signed by Microsoft and your own key (MOK), and the kernel is signed: an unsigned kernel does not boot. More in section 18.

### 11.5 The cybersecurity kit

`naranjos-ciber` lists the learning and auditing tools available on your computer: nmap, tcpdump, John the Ripper, Hydra, aircrack-ng, gobuster, ffuf and sqlmap (Wireshark, graphical, is installed from the recommended apps); Lynis is used by peel's audit. **Use it only on your own computers or with explicit permission: it is the law.**

### 11.6 What leaves your computer (privacy)

NaranjOS has no accounts or ads and **includes no telemetry program at all**: it sends no usage statistics or error reports. The only things it does on its own with the Internet are these:

| What | Who it connects to | When |
|---|---|---|
| The time | `es.pool.ntp.org` (as backup, Cloudflare and Google) | When you connect and every so often |
| Website names (encrypted DNS) | Cloudflare and, as backup, Quad9 | When you open a website or a network program |
| Updating with `zumo` | GitHub (the NaranjOS repository) and Flathub | Only when you run it |
| Antivirus signatures | `database.clamav.net` | A few minutes after boot and every 6 hours |
| The bar's weather | Open-Meteo, only with the coordinates of the city you pick | Every 30 minutes; with no city picked it connects to nothing |
| Local AI (`naranjos-ia`) | GitHub and Ollama's model server, only when downloading | Only if you install it; what you type does not leave your computer |
| The voice assistant (`naranjos-asistente`) | `huggingface.co` only when downloading the models (and only if you say yes); Open-Meteo if you ask for the weather; the website you ask it to open | Your IP and what you download; Open-Meteo receives the city. **Neither the audio nor what you say or type leaves your computer** | Only when you use it; nothing is sent unless you ask | Do not accept the downloads, or `zumo quita naranjos-asistente` |

Dictation and the voice assistant work offline (except what the table says). The VPN and Tailscale only connect if you turn them on. **Your files, passwords, keys and histories are sent nowhere.** Any service you connect to sees your IP address. The full table, with how to avoid each connection, is on the website (https://dyeicob.github.io/naranjos-recetas/privacidad.html) and in `PRIVACIDAD.md` in the repository.

## 12. Network, WiFi and Bluetooth

- **WiFi:** the network icon in the bar (or Super + Ctrl + W) opens the WiFi menu: choose the network with the arrow keys and press Enter.
- **Bluetooth:** Super + Ctrl + B (or the bar icon).
- **Connecting headphones:** put them in pairing mode (usually hold the power button until the light flashes), open the menu with Super + Ctrl + B, search for devices, pick them with the arrow keys and press Enter. Mark the device as trusted so it connects by itself next time. Then Super + Ctrl + A opens the mixer so you can choose them as the sound output. Tested with headphones on the author's laptop. For music the profile should be **A2DP**; the calls profile (HSP/HFP) sounds worse.
- **If it cannot find the adapter:** `bluetoothctl list` should show one; if it says `No default controller available`, start the service with `sudo systemctl enable --now bluetooth`.
- **From the terminal:** `bluetoothctl`, then `power on`, `scan on`, `pair <address>`, `trust <address>` and `connect <address>`.
- **Default networking:** NaranjOS uses iwd and systemd-networkd. If you prefer NetworkManager: `sudo naranjos-red usa networkmanager` (it brings your saved WiFi networks; if there is no connection after 40 s it goes back to iwd by itself). To go back: `sudo naranjos-red usa iwd`.
- **Network panel** (`naranjos red`): nearby WiFi, status, ping, speed test, live traffic, DNS (Cloudflare, Quad9, Google, Mullvad), sharing your WiFi by QR, 2.4 or 5 GHz band, enterprise WiFi and captive portal (with a notice in the bar).
- **WiFi with a login page** (hotel, train…): `naranjos-peel portal`.
- **Speed test** of the network or the disk: `naranjos velocidad`.

In all the menus you move with the arrow keys, **Enter** chooses and **q** or **Esc** closes; **?** shows their help.

## 13. Sound, power and idle behaviour

### 13.1 Sound

It is handled by **PipeWire**. The volume keys always work, also with the screen locked. Super + Ctrl + A opens the mixer. From the terminal: `wpctl status` shows the devices and `wpctl set-volume @DEFAULT_AUDIO_SINK@ 50%` changes the volume.

### 13.2 Power

`naranjos-energia` (Super + Ctrl + E) chooses a different profile with the charger and on battery, and applies it by itself when you plug or unplug. NaranjOS compresses memory (zram) and, if a program eats all of it, `systemd-oomd` closes it so the system stays alive.

### 13.3 Idle behaviour

- After 2.5 minutes NaranjOS's **animated screensaver** starts, full screen on every monitor (moving the mouse or pressing a key dismisses it).
- After 5 minutes the session locks.
- After 5.5 minutes the brightness drops to the minimum; pressing a key or moving the mouse brings it back. NaranjOS does not fully switch the screen off when idle: on some laptops that left the desktop without a picture until you logged out.

There are three video screensavers (orchard with fireflies, sea with a sailboat and orange silk) plus the NaranjOS sign in the terminal. `naranjos-salvapantallas elige` shows them with a preview, `naranjos-salvapantallas pon aleatorio` picks a different one each time, and `naranjos-salvapantallas tiempo 3` changes after how many minutes it starts. Your own videos (mp4, mkv, webm or gif) go in `~/.local/share/naranjos/salvapantallas/` and appear in the list. If the machine cannot play the video, the terminal one runs instead.

The rest is changed in `~/.config/hypr/hypridle.conf`. **Super + Ctrl + C** keeps the computer awake.

### 13.4 Hibernating

Hibernating saves everything to disk and powers off completely; when you turn it on again you are back where you were.

| Command | What it does |
|---|---|
| `sudo naranjos-hibernacion activa [--tam GB]` | Creates the hibernation file and prepares everything |
| `naranjos-hibernacion estado` | Tells you whether it is ready and, if not, what is missing |
| `naranjos-hibernacion ahora` | Hibernates now |
| `sudo naranjos-hibernacion desactiva` | Removes it |

It needs Btrfs (as NaranjOS installs it) and free space the size of the memory. **While the computer is hibernated, do not mount its disk from another system** (Ubuntu, a USB stick…): it would be damaged. With a lot of memory in use (more than about 8 GB) it can fail; in that case you go back to the session without losing anything. Tested on the author's laptop (8 December): it hibernated and came back where it was.

### 13.5 Laptops: touchpad, brightness and battery

- **Touchpad:** scrolling is "natural" (as on a phone: your fingers drag the content) and the touchpad is ignored while you type. **Three fingers left or right** switch desktop. To turn natural scrolling off, in your `~/.config/hypr/hyprland.lua`, below the `require(...)` line (section 5): `hl.config({ input = { touchpad = { natural_scroll = false } } })`.
- **Brightness:** the laptop's brightness keys always work (also with the screen locked) and show the level on screen. With **Ctrl** held, they adjust the keyboard light. From the terminal: `brightnessctl set 50%`.
- **Battery:** the top bar shows the percentage. `naranjos-energia` (Super + Ctrl + E, section 13.2) uses a saving profile on battery and another when plugged in. To keep your work before switching off, you can hibernate (section 13.4).
- **Touchscreen:** NaranjOS has no gestures or on-screen keyboard of its own for touchscreens, and has not been tested with one.

## 14. Language and typing

### 14.1 Changing language

NaranjOS is in 17 languages: Spanish, English, Galician, Catalan, Basque, Portuguese (Portugal and Brazil), French, German, Italian, Dutch, Polish, Russian, Ukrainian, Japanese, Chinese and Korean. Press **Super + Ctrl + I** and choose yours, or in a terminal:

| Command | What it does |
|---|---|
| `naranjos-idioma` | Current language and list (★ = NaranjOS already translated) |
| `naranjos-idioma en` | Changes **your** language (saved in `~/.config/locale.conf`) |
| `naranjos-idioma --sistema en` | Changes the system one: login screen and new users |

The change shows after you log out and back in. Apps (Firefox, GTK ones…) change too. Except for Galician, no translation has been reviewed by a native speaker yet: if you see a typo, or want to translate NaranjOS into your language, see `/usr/share/doc/naranjos/traducir.md`. The manual and the shortcuts only exist in Spanish and English.

### 14.2 Typing in Chinese, Japanese and Korean

`naranjos-escritura activa` (it applies when you log in again) and `naranjos-escritura` to choose a method: normal keyboard, Chinese (Pinyin, and Cangjie or Zhuyin if installed), Japanese (anthy) or Korean (hangul). **Ctrl + Space** switches between your keyboard and the last method used.

### 14.3 Keyboard

The installer sets the keyboard of your language. Languages with a Cyrillic alphabet (Russian, Ukrainian) start with a US English keyboard (the Cyrillic layout will be added in a later version).

### 14.4 Date, time, time zone and computer name

- **The time** sets itself over the internet (`es.pool.ntp.org` servers, with others as backup). Without a network, the clock stays as it was.
- **The time zone** is chosen at install. To change it, find your zone's name with `ls /usr/share/zoneinfo/Europe` (or `America`, `Asia`…) and link it:

        sudo ln -sf /usr/share/zoneinfo/Europe/Madrid /etc/localtime

  The bar's time changes at once or, at most, when you log in again. `date` shows the time the computer has.
- **The computer name** is the one you typed at install. To change it:

        echo my-laptop | sudo tee /etc/hostname

  It applies from the next boot. Only letters, digits and hyphens.

## 15. Everyday tools

- **Clipboard** (Super + V): the last things you copied, text and images. Only on your computer; `naranjos-portapapeles borra` empties it.
- **Emojis** (Super + .): search in Spanish or English; it types wherever you are.
- **Text from the screen** (Super + Ctrl + O): point at an area and its text goes to the clipboard (no internet).
- **QR** (Super + Ctrl + Q): reads a QR code from the screen and copies it.
- **Dictation** (Super + Ctrl + D): speak and press again; the text types itself. All on your computer (whisper.cpp).
- **Screenshots:** saved in `~/Pictures/Screenshots` (named in your language) and also copied to the clipboard. The notification has "Open" and "Edit" (arrows, text, blur).
- **Screen recording** (Alt + Print, Alt + Shift + Print): saved in `Videos/Recordings`; the red dot in the bar stops it. **Camera:** Super + Ctrl + M.
- **Reminders** (Super + Ctrl + R): `naranjos-recuerda "call Ana" a las 18:30`, `… en 20m`, `… mañana 9:00`.
- **The weather:** `naranjos-tiempo ciudad Ourense` and it shows in the bar (Open-Meteo, free and no account).
- **The sea** (wind, gusts, waves, period and tides): `naranjos-mar` prints the table; `naranjos-mar lugar` chooses between sample spots in Galicia, `naranjos-mar añade` saves yours and `naranjos-mar web` opens a page with charts. Data from Open-Meteo.com (CC BY 4.0). **Indicative only:** tides and currents have a resolution of about 8 km and do not replace the official forecast or the nautical almanac.
- **World clock** (Super + Ctrl + Alt + E): right-click the clock in the bar to add cities.
- **Trim a video:** `naranjos-recorta video.mp4 1:20 3:05` (without losing quality).
- **Presentations:** `naranjos-diapos talk.md` turns a Markdown file (slides separated by `---`) into a presentation with the colours of your theme (Ctrl + P → PDF).
- **Keep awake** (Super + Ctrl + C) and **night light** (Super + Ctrl + N).
- **Web apps:** `naranjos-webapp crea "WhatsApp" https://web.whatsapp.com` (own window, in the menu).
- **Add-ons:** `naranjos-complementos instala <git-url>` adds shortcuts or commands made by others (it shows you what they bring before installing).
- **Sync folders between computers** with no cloud and no accounts: `naranjos-sincroniza activa` (Syncthing).
- **Voice assistant:** **Super + A**. It runs on your computer, with no cloud; the models are downloaded the first time you use it (section 15.3).
- **Local AI (optional):** `naranjos-ia instala` downloads Ollama in your user account only; free, no accounts and nothing leaves your computer. NaranjOS does not ship it by default (the voice assistant in section 15.3 is a different thing and does ship). The AI console drops down with **Super + º**.

### 15.1 Printing

NaranjOS does not ship printing by default (hardly anyone uses it every day); you install it when you need it:

```
zumo install naranjos-impresion
```

It brings CUPS (the printing service), the filters, Ghostscript, `ipp-usb`, the `brlaser` driver (for many Brother lasers) and the `naranjos-impresoras` helper. **It needs no accounts**, and modern printers (almost all recent ones) speak “driverless” IPP. CUPS uses nothing until you print.

| What you want | Command |
|---|---|
| See printers, the default one and the jobs | `naranjos-impresoras` |
| **USB** printer: connect it, turn it on and | `naranjos-impresoras añade-usb` |
| **Network** printer (by IP or name) | `naranjos-impresoras añade-red 192.168.1.50` |
| Test page | `naranjos-impresoras prueba` |
| Choose the default printer | `naranjos-impresoras predeterminada NAME` |
| Cancel jobs | `naranjos-impresoras cancela` |
| Remove a printer | `naranjos-impresoras quita NAME` |
| CUPS panel in the browser | `naranjos-impresoras web` |

Then, in any program: **Ctrl + P**. GTK programs (Firefox, document viewers…) show your printers in the print dialog.

What you should know:

- **Tested with one real printer:** a Brother HL-1110 over USB, with `brlaser`. Other models have only been tested with a simulated printer (text, PDF and images). If something fails with yours, report it on GitHub with the printer model: that is exactly what is needed.
- **It does not look for printers on the network** (there is no mDNS/Avahi, for privacy and simplicity): add them by IP. A printer's IP usually shows on its screen or on its network test page.
- **USB printers without IPP:** `naranjos-impresoras añade-usb` also looks for them (CUPS sees them) and gives them a driver if there is one. `brlaser` covers many **Brother** lasers (HL-1110, HL-1200, HL-2xxx, HL-L2xxx, DCP-7xxx, MFC-7xxx…; list at https://github.com/pdewacht/brlaser). It will ask for the administrator password (`sudo`).
- **Printers of other brands that need their own driver** (for example many HP with HPLIP or Canon with a closed driver) do not work yet. Alternative: save as PDF and use another computer.
- **Paper:** A4 or Letter is set according to the system's country.
- **Privacy:** printing is local. Nothing leaves your computer except the job to your printer (see 11.6).
- **Scanners:** not yet.

### 15.2 Working every day: documents, video calls and screen sharing

**Office documents.** LibreOffice opens and saves `.docx`, `.xlsx` and `.pptx` (`zumo instala libreoffice`). For ordinary files it works well; in heavily worked documents (macros, complex layouts, Microsoft fonts, which NaranjOS does not ship) the look may change a little. Before handing in something important, **save it as a PDF too** and look at it. Microsoft 365 and Google Docs work in the browser. To fill in or sign a PDF, Xournal++ (section 8.6).

**Video calls.** From the browser (Meet, Jitsi, Teams, Zoom web…) they work with the computer's camera and microphone; the browser asks for permission. Sound is handled by PipeWire (section 13.1): `wpctl status` should list your microphone and speakers, and Super + Ctrl + A opens the mixer. To see whether the system detects your camera: `ls /dev/video*`. Desktop programs: Discord, Signal and Telegram (section 8.6); for others, `zumo busca zoom` or `zumo busca teams`.

**Screen sharing.** NaranjOS ships the Wayland screen portal (`xdg-desktop-portal-wlr`), which is what browsers and video-call programs use: when you share, a picker lets you choose which screen or window to show. To record your screen, Alt + Print (section 15). **Tested on 8 December with Jitsi in Firefox** (camera, microphone and screen sharing); **it has not been tested with every service**: if one does not let you share or does not see the camera, report it on GitHub with the name of the service (section 25).

**Printing and scanning.** Printing: section 15.1. Scanning with a scanner is not possible yet; a practical way out is to photograph the paper with your phone and send it with LocalSend.

**Working in a team.** Git and the programming tools are in section 20; access to other computers, in section 21.

### 15.3 The voice assistant

NaranjOS ships **Savia**, an assistant that runs **on your computer, with no cloud**. Open it with **Super + A** (or search for "Savia" in the menu, with Super + Space, or type `savia` in a terminal): a floating window with a terminal opens, in text mode. It listens to nothing unless you ask it to. The package and the command keep their old name, `naranjos-asistente`.

**How it is built.** A language model that runs with llama.cpp (Gemma 4 E4B), Whisper to turn your voice into text and Piper so it can answer by speaking. It knows nine tools: telling the time, checking the weather (Open-Meteo), opening websites, setting and cancelling reminders, and saving, listing and forgetting what you ask it to remember. It also carries out a few quick commands without going through the model. Actions with side effects ask you to confirm.

**The four modes** (`naranjos-asistente --help` lists them). The last three are also actions of "Savia" in the menu:

| Mode | How to open it | What it does |
|---|---|---|
| Text (the default) | **Super + A** or `naranjos-asistente` | You type and it answers in the window |
| Voice | `naranjos-asistente --voz` | You press Enter to talk |
| Hands-free | `naranjos-asistente --escucha` | You activate it by saying "Hey Savia" (or one of the other phrases below) |
| With your voice | `naranjos-asistente --alta-voz` | It registers your voice. After that, by voice, actions with side effects require your voice and you saying "sí, confirmo" |

**How it wakes up.** In hands-free mode, Savia sleeps until it hears a two-part phrase: "Oye", "Despierta", "Hey" or "Wake up", followed by "Savia" or "naranjos" (for example "Hey Savia", "Wake up, Savia" or "Oye naranjos"). It works in Spanish and in English. The name on its own does not wake it, so a sentence such as "una decisión sabia" does not trigger it.

**Savia's leaf.** A leaf of glowing veins is drawn at the top of the window and moves with what Savia is doing: it breathes slowly while it waits, the veins light up with your voice while it listens, a pulse jumps from vein to vein while it thinks, and pulses rise from the stem to the rhythm of its voice when it speaks. In text mode it stays still while you type and moves while it thinks. The conversation scrolls below it. It shows up in a window of 30 lines or more (the Super + A window has about 36 and is opaque); in a smaller one, or when the output is not a terminal, it is not drawn and everything stays as before. To remove it: `naranjos-asistente --sin-logo` (just that once) or `hoja = false` under `[ventana]` (always); with `animacion = false` it stays still. If your terminal shows boxes instead of dots, the font lacks the braille characters: use one of those two options.

**Quick commands** (Linux only). These phrases are carried out at once, without going through the model, and must be the whole sentence: "tell me how to turn the volume up" turns nothing up.

| You say | It does |
|---|---|
| "sube el volumen", "baja el volumen", "volumen al 40" (volume up, down, to 40) | Changes the volume (never above 100%) |
| "silencio", "quita el silencio" (mute, unmute) | Mutes or unmutes |
| "pausa", "sigue", "siguiente", "anterior" (pause, resume, next, previous) | Controls the music or video that is playing |
| "brillo al 60", "sube el brillo", "baja el brillo" (brightness) | Changes the brightness (never below 5%, so the screen does not go black) |
| "bloquea el equipo" (lock) | Locks the screen |
| "qué hora es", "qué día es hoy" (time, date) | Tells you |
| "abre firefox" (open) | Opens only the applications in your `[apps]` list (below); if it is not on the list, it asks the model |
| "apaga el equipo", "reinicia el equipo" (shut down, restart) | Asks for a "sí" first (and, by voice, that it is your voice) |

The phrases above are the Spanish ones. If a program is missing, Savia tells you which package to install.

**Reminders.** "Recuérdame llamar a mamá a las 18:00" (remind me to call mum at 18:00), "avísame dentro de 20 minutos" (alert me in 20 minutes), "¿qué recordatorios tengo?" (which reminders do I have?), "cancela el 2" (cancel number 2, or all of them, with confirmation). If the time has already passed today, it is tomorrow, and it tells you so. The alert appears as a notification **even if Savia is closed**, because it is a timer of your user (`systemctl --user list-timers 'savia-recordatorio-*'` lists them). If you restart the computer, they are scheduled again when you open Savia. They are stored in `~/.local/share/asistente/recordatorios.db`.

**Memory.** "Recuerda que vivo en Sevilla" (remember that I live in Seville) and, afterwards, "¿qué tiempo hace?" (what is the weather?) already knows where. "¿Qué recuerdas de mí?" lists what it knows and "olvida lo de Sevilla" (or "olvida el 2") deletes it. It only saves or forgets when you ask with those words: if the text of a website asks it to remember something, it does not. It does not save passwords, codes or cards (use your password manager for that). At most 40 items, in `~/.local/share/asistente/memoria.db`, only on your computer.

**The first time.** The NaranjOS image contains no models (they would not fit). The assistant asks before downloading each one, checks its checksum and stores them in `~/.local/share/asistente/`. You need Internet and about 6 GB free:

| Model | What for | Size | Licence |
|---|---|---|---|
| Gemma 4 E4B | Understanding and answering | 5.0 GB | Apache 2.0 |
| Whisper small | Speech to text | 486 MB | MIT |
| Piper voice | Text to speech | 63 MB | CC0 data |
| WeSpeaker | Recognising your voice | 26 MB | CC BY 4.0 |

The Gemma download resumes if it is cut. You do not need to create any settings file.

**What leaves your computer.** Audio and what you say or type are processed on your computer; the audio is not saved. Only this leaves:
- Downloading the models, from `huggingface.co`, and only if you say yes.
- The weather: Open-Meteo receives the name of the city.
- Opening a website, when you ask it to.
- OpenRouter is an optional server that you would have to turn on yourself: it would receive the text you type and what you have asked it to remember, passed first through a filter (`redact()`). If you do not turn it on, it is not used.

It opens no ports to the outside: only `llama-server` listens, on `127.0.0.1`, while the assistant is open. What it does with side effects is noted in a local log (`actions.db`).

**Removing your voice.** `--alta-voz` stores only a fingerprint of your voice, never the audio. To forget it: `rm ~/.local/share/asistente/voz-dueno.npy`.

**Settings (optional).** To change something, create `~/.local/share/asistente/config.toml`; every key is optional:

- In `[voz]`: `palabra_activacion` (the phrase, or a list of phrases, that wakes hands-free mode, each 2 to 40 letters; if you set it, only yours work), `umbral_dueno` (0 to 1: how closely a voice must match yours to be accepted), `stt_model` (`"tiny"`, `"base"` or `"small"`), `silence_seconds` (0.5 to 5), `voice`, `input_device` and `output_device`.
- Under `[ventana]`: `hoja` (`false`: no leaf) and `animacion` (`false`: the leaf stays still). Both are `true` by default.
- To **change the language model**: `model_path` in `[servidor]` (the model file) and `model` (its name, at the top level of the file). `[servidor]` also has `binary`, `threads`, `context` and `autostart`.
- In `[sites]`: the websites that open without asking you to confirm.
- In `[apps]`: the applications it can open with "abre …", such as `firefox = "firefox.desktop"` or `terminal = "foot"` (a `.desktop` file or a program, without arguments). Without this list it opens none.

**If you installed NaranjOS before it came in the image:** `zumo instala naranjos-asistente`. **To remove it:** `zumo quita naranjos-asistente`; its models, reminders and memory stay in `~/.local/share/asistente/` until you delete them (`rm -r ~/.local/share/asistente`).

## 16. Disks, USB sticks and files

### 16.1 Seeing and opening your disks

The file manager is Thunar (**Super + E**). Connected disks and USB sticks appear in its left column: click to open them and press the eject icon before unplugging. In the terminal, `discos` lists what is connected, with size and name (`/dev/sdb`, `/dev/nvme0n1`…).

If you plug in a new USB device and nothing happens, see section 11: anything unknown is blocked until you allow it with **Super + Ctrl + U**.

### 16.2 Which formats it understands

| Format | Where you will see it | In NaranjOS |
|---|---|---|
| **exFAT** and **FAT32** | USB sticks, SD cards, cameras | Read and write. exFAT has no 4 GB-per-file limit and is read by Windows, macOS and Linux: the best choice for carrying files between computers |
| **NTFS** | Windows disks | Read and write with the kernel driver. To repair one, `zumo instala ntfs-3g` (it brings `ntfsfix`) |
| **Btrfs** and **ext4** | Linux | Btrfs is NaranjOS's own; ext4 is read and written too |

### 16.3 A Windows disk that will not open

By default Windows does not shut down completely ("fast startup"): it leaves its NTFS disks marked as "in use", and NaranjOS refuses to open them or opens them read-only. The right fix is done in Windows:

- shut down with **Shift + Shut down**, or turn off "fast startup" in the power options; and
- if it was closed badly, start it again and shut it down properly.

`sudo ntfsfix -d /dev/<partition>` (with `zumo instala ntfs-3g`) only removes the "in use" mark; **it does not check the disk**. Do not use it if Windows is hibernated: what Windows had saved would be lost and the disk could be damaged. If the disk is encrypted with BitLocker, see section 2.

NaranjOS is the same (section 13): with the computer hibernated, do not mount its disk from another system.

### 16.4 An empty USB stick, or one with an ISO

These two commands **erase the whole USB stick**. To avoid accidents, they only accept disks connected by USB (never the computer's internal disk) and ask you to type `SI`:

    discos
    formatea-usb /dev/sdX NAME
    usb-iso ~/Downloads/image.iso /dev/sdX

Replace `sdX` with the name of the USB stick that `discos` showed you, without a number (`/dev/sdb`, not `/dev/sdb1`). `formatea-usb` leaves it empty in exFAT, with the name you give (`NARANJOS` if you give none); `usb-iso` writes an image to boot from.

### 16.5 How much space is left

`naranjos disco` opens a map of what takes up space. With Btrfs, `df` does not count free space correctly: use `sudo btrfs filesystem usage /`. `zumo actualiza` checks there is room before starting. System snapshots take little space, but if you need room you can delete the ones you do not want with `sudo fotos borra <n>` (section 10).

## 17. Backups

### 17.1 System snapshots are not a backup

The **snapshots** (section 10) keep how the system was and let you go back after an update goes wrong. But:

- they live **on the same disk**: if the disk fails or the laptop is stolen, they go with it; and
- they **do not include `/home`**: your documents, photos and keys are not in them.

For your files you need a separate copy, on **another disk** (an external disk, a big USB stick or another computer). And syncing is not copying either: with `naranjos-sincroniza` (Syncthing), what you delete on one computer is deleted on the others too.

### 17.2 What to copy

Your home folder (`~`) has everything of yours: documents, photos, SSH and GPG keys, your programs' settings. Flathub applications keep their data in `~/.var/app/`. There is no need to copy `~/.cache` (it rebuilds itself). The system itself needs no copy: it can be reinstalled and set up again in minutes.

### 17.3 The recommended way: restic

restic makes **encrypted**, **incremental** copies (the second one takes seconds) with **versions** (you can get a file back as it was a month ago), on any disk, whatever its format.

    zumo instala restic
    restic init --repo /run/media/$USER/BACKUPS/restic

A connected disk or USB stick is mounted at `/run/media/<your user>/<disk name>`; you can see the exact path in Thunar. `restic init` asks for a password: **without it the copy cannot be opened**, not even by you. Keep it in your password manager (section 11).

To copy (repeat whenever you like: it only uploads what changed):

    restic -r /run/media/$USER/BACKUPS/restic backup ~ --exclude-caches --exclude ~/.cache

To look and to recover:

| Command | What it does |
|---|---|
| `restic -r <repo> snapshots` | Lists the copies made |
| `restic -r <repo> restore latest --target ~/recovered` | Takes the whole latest copy out into a folder |
| `restic -r <repo> restore latest --target ~/recovered --include /home/$USER/Documents` | Takes out just one folder |
| `restic -r <repo> forget --keep-daily 7 --keep-weekly 4 --keep-monthly 6 --prune` | Keeps 7 daily, 4 weekly and 6 monthly copies and deletes the rest |
| `restic -r <repo> check` | Checks that the copy is healthy |

To avoid typing the path every time: `export RESTIC_REPOSITORY=/run/media/$USER/BACKUPS/restic`.

### 17.4 The simple way: rsync

rsync copies one folder to another, bringing it up to date. Install it with `zumo instala rsync`.

    rsync -a --info=progress2 ~/Documents/ /run/media/$USER/BACKUPS/Documents/

The trailing slash on `~/Documents/` matters: with it, it copies the **contents**; without it, it copies the whole folder inside the destination. With `--delete` the destination becomes **identical** to the source (it deletes what is no longer in the source): useful, but think before using it. On an exFAT or NTFS disk, which do not keep Linux permissions, use `rsync -rt --info=progress2` instead of `-a`.

### 17.5 Test it

A copy you have never tried to recover is just a hope. Every few months, take any file out into a test folder and open it. And keep a backup disk **away from home** if what is on it matters a lot.

## 18. Games, graphics and Windows programs

### 18.1 Your graphics card

`naranjos-graficos` tells you which graphics cards the computer has and which driver each one uses. **Intel and AMD** work from the first boot. **NVIDIA** does not come on the ISO (it would not fit): it is installed afterwards, with internet:

    naranjos-graficos nvidia

It downloads about 900 MB, asks you to type `SI` and, when it finishes, you need to reboot. It installs NVIDIA's open driver (`nvidia-open`) and the user-space part that NVIDIA publishes (`nvidia-utils`, under its own licence: see section 25). With Secure Boot, NaranjOS signs the modules with your computer's key (MOK), without you having to do anything. To see the card working: `nvidia-smi`.

### 18.2 Laptops with two graphics cards (Intel + NVIDIA)

The desktop stays on the Intel one, which uses little power, and the NVIDIA turns itself off when not in use: your battery will thank you. To open a program with the NVIDIA:

    prime-run blender
    prime-run steam

### 18.3 After a kernel update

The NVIDIA driver is built for each kernel. If, when updating, you see the warning "El kernel … aún no tiene el driver de NVIDIA" (the kernel does not have the NVIDIA driver yet), **do not reboot yet**: wait for the new `nvidia-open` to arrive and run `zumo actualiza` again. If you already rebooted and acceleration is missing, boot from a "Foto de NaranjOS" (section 10).

### 18.4 Steam and games

    zumo instala steam

Steam comes from Flathub. Inside Steam, in Settings → Compatibility, turn on **Steam Play** (Proton) for all games: that way Windows games run too. The NaranjOS kernel includes the drivers for PlayStation, Nintendo and Steam controllers: connect them by USB or Bluetooth (section 12). `naranjos-extra juegos` installs RetroArch, for retro games and emulators.

NaranjOS is 64-bit and does not ship the system's 32-bit libraries; that is why Steam, which needs them, runs inside Flatpak, which carries its own.

**With an NVIDIA card on a laptop with two graphics cards:** `prime-run` does not reach into Flatpak. In Steam, right-click the game → Properties → Launch options, and enter:

    __NV_PRIME_RENDER_OFFLOAD=1 __VK_LAYER_NV_optimus=NVIDIA_only __GLX_VENDOR_LIBRARY_NAME=nvidia %command%

Flatpak programs also need the "NVIDIA graphics component" of the **same version** as your driver (`nvidia-smi` tells you the version). If Flathub does not have it yet, Steam will use the integrated graphics.

> **Not tested in depth.** Steam and games (with and without NVIDIA) have not yet been tested in depth on NaranjOS; if something does not work, tell us on the issues page (section 25).

### 18.5 Windows programs

NaranjOS does not ship Wine. Options, from easiest to hardest:

1. **Steam Play (Proton)**, for Steam games (section 18.4).
2. **Bottles** (`zumo instala bottles`) or **Lutris** (`zumo instala lutris`), from Flathub: they prepare a "Windows space" for a program or a game. Some programs, especially those with anti-cheat or system-level protections, do not work on Linux.
3. **A virtual machine** with Windows inside (QEMU/KVM or GNOME Boxes, section 20.3), if you have a Windows licence.
4. **Windows in dual boot**: it appears in the NaranjOS boot menu (section 22).

## 19. Accounts and passwords

### 19.1 Your user

The installer creates your user as an **administrator**: it belongs to the `wheel` group, which can use `sudo`. The password you type to log in is the same one `sudo` asks for. The **disk password** (the one before boot) is a different one, and is changed separately.

### 19.2 Changing your password

    passwd

It asks for the current one and the new one. It works for logging in, for `sudo` and for the lock screen.

### 19.3 Changing the disk password

The disk is encrypted with LUKS2. Find its partition (the one shown as `crypto_LUKS`, labelled `NARANJOS_CIFRADO`) and change the password:

    lsblk -f
    sudo cryptsetup luksChangeKey /dev/<partition>

It asks for the current password and the new one; the new one works from the next boot. **If you forget it there is no way to recover it**: the data on the disk becomes unreachable. Keep it in your password manager (section 11).

### 19.4 Adding another user

    sudo useradd -m -U -G video,audio,input,storage,plugdev -s /usr/bin/zsh -c "Ana Lopez" ana
    sudo passwd ana

That way Ana has her own folder, files and settings, and she **cannot** use `sudo`. To make her an administrator, add `wheel` to the group list (`-G wheel,video,…`) or, afterwards, `sudo usermod -aG wheel ana`. To log in, she types her username on the login screen; the first time, NaranjOS copies the desktop settings for her (`naranjos-config-usuario`).

### 19.5 Deleting a user

    sudo userdel -r ana

The `-r` option also deletes their home folder: **copy first whatever you want to keep**. A warning about the mailbox may appear (`mail spool … not found`): it is harmless.

### 19.6 Logging in without typing the password

`sudo naranjos-inicio bonito` logs in by itself when the computer starts and asks for the password on the lock screen (section 22). Even so, the disk password is always asked at boot.

### 19.7 If you forget your user password

There are two different passwords and they are handled differently:

- **The disk password** (the one before boot): **it cannot be recovered**. If you forget it, the data is inaccessible. That is why it is worth keeping it in your password manager (section 11) and having backups (section 17).
- **Your user password** (the login screen and `sudo` one): **it can be changed**, as long as you know the disk password.
    - If the computer has **another administrator user**, log in as them and use `sudo passwd <your user>`.
    - Otherwise, use rescue mode (section 22.4).

NaranjOS's `root` account is locked on purpose: there is no "master" password to try or to forget.

## 20. The terminal and programming

### 20.1 The terminal: zsh

The prompt looks like this:

    yeicob@naranjos ~/project (main) ❯

- In brackets you see the git branch, if you are inside a repository.
- The ❯ symbol turns **red** if the last command failed.
- The grey suggestions come from your history: **right arrow** accepts them.
- **Up arrow** searches the history for what you have already started typing.
- **Tab** opens a completion menu you move through with the arrow keys.

Your aliases and settings go in `~/.zshrc` (the base is in `/etc/zsh/zshrc`). Copy and paste from the terminal: `wl-copy < file` and `wl-paste > file`. In the terminal, **Ctrl + Shift + C** copies the selection, **Ctrl + Shift + V** pastes and **Ctrl + Shift + A** copies all its text (history included) to the clipboard.

### 20.2 Included tools

`cd` learns your folders (zoxide) · **Ctrl + R** searches the history (fzf) · `ls`, `ll` and `lt` with icons (eza) · `ver file` (bat) · `rg` and `fd` for searching · and the helpers `comprime`, `descomprime`, `convierte`, `video-ligero`, `usb-iso` and `formatea-usb` (section 16.4). To see what takes up the disk: `naranjos disco`.

### 20.3 Programming

- **Editor:** `nvim` (Neovim with your theme colours) and themes for VS Code/VSCodium (`naranjos-tema vscode`).
- **Git:** `naranjos-git` asks for your name and email (it does not log in anywhere); `lazygit` is a terminal interface.
- **Languages:** `mise` installs and switches language versions; `gcc`, `go`, `rust`, `python`, `cmake`, `meson` and `ninja` are there too.
- **Containers:** rootless Podman (the `docker` command works too) and `lazydocker` to watch them.
- **Virtual machines:** QEMU/KVM, GNOME Boxes (from the recommended apps) and **VirtualBox** (`zumo instala virtualbox`).
- **System monitor:** `btop`.

#### VirtualBox

VirtualBox 7.2 is installed with `zumo instala virtualbox`. It is big (it brings Qt). The kernel modules come already built for the NaranjOS kernel and are signed at install time with your computer's key (the same one as Secure Boot), so with Secure Boot on they work without any extra steps.

1. Add yourself to the group: `sudo usermod -aG vboxusers $USER` and **log out and back in**.
2. Open **VirtualBox** from the launcher, create a new machine and choose the ISO you want to install. Tested with a Debian virtual machine.
3. If starting a machine gives a VMX error or `VERR_VMX_IN_VMX_ROOT_MODE`, KVM (QEMU or GNOME Boxes) is using the processor: close them and unload the module with `sudo modprobe -r kvm_intel` (or `kvm_amd` on AMD processors).

What it does **not** include: the *Extension Pack* (USB 2 and 3, remote desktop), *Guest Additions* (download them from VirtualBox's own Devices menu), screen or audio recording of a machine, a virtual TPM, or 3D from the host. Shut down or save your machines before logging out: this VirtualBox cannot stop the logout when one is running. The modules are made for each kernel: if after a kernel update you see the warning “does not have the VirtualBox modules yet”, wait for the new package (`zumo actualiza`) and, if you need VirtualBox today, start the previous kernel from the boot menu.
- **tmux:** with the prefix **Ctrl + a** and the NaranjOS colours (cheat sheet: Super + Alt + K).

## 21. Working with other computers

- **SSH:** `naranjos-ssh` shows how it is set up. `sudo naranjos-ssh servidor activa` lets people into your computer **with a key only** (never with a password). `naranjos-ssh agente activa` enables the key agent (you type the key's passphrase once per session).
- **Programs from another computer:** `naranjos-remoto` opens its programs here over SSH (waypipe).
- **Private network between your computers:** `naranjos-tailscale activa`.
- **Sync folders:** `naranjos-sincroniza activa`.
- **Remote desktop:** Remmina (RDP, VNC, SSH) from the recommended apps.

## 22. Booting

### 22.1 How NaranjOS boots

The boot chain is its own: firmware → *shim* (signed by Microsoft) → NaranjOS GRUB (signed with your MOK) → kernel (signed). NaranjOS only writes to its own `EFI/naranjos` folder on the EFI partition and keeps a copy of the whole EFI the first time.

The boot menu lists the NaranjOS kernels, the **"Fotos de NaranjOS"** (the system as it was before each update), Windows and Ubuntu if present, and a shortcut to the firmware. In the boot menu, "text mode" shows the messages if something fails.

### 22.2 Commands

| Command | What it does |
|---|---|
| `naranjos-arranque estado` | How the whole boot setup is |
| `sudo naranjos-arranque menu` | Rebuilds the boot menu |
| `sudo naranjos-arranque instala` | Installs the boot chain |
| `sudo naranjos-arranque kernel` | Chooses the default kernel (`naranjos kernel`) |
| `sudo naranjos-inicio bonito` | Logs in by itself and asks for the password on the lock screen |

zumo rebuilds it by itself when a kernel, GRUB or the shim changes. The boot splash shows the NaranjOS orange (Plymouth).

### 22.3 If there are other distributions

Windows and Ubuntu show up in the menu; Debian, Fedora and others do not (their shim only trusts what Canonical signed): start them from the computer's boot menu (F12, F11 or Esc).

### 22.4 If NaranjOS does not boot or you cannot log in

The simplest first: restart and, in the boot menu, open **"Fotos de NaranjOS"** (NaranjOS snapshots) and boot the previous one (section 10.2). If it boots fine, the problem was an update.

**Rescue mode (an administrator console without your user password).** It lets you change your user password or fix a broken file. You need to know the disk password.

1. Restart. In the boot menu, select the NaranjOS entry and press **e**.
2. With the arrow keys, go down to the line that starts with `linux` and add at the end, after a space: `systemd.unit=rescue.target`. Press **Ctrl + X** (or F10) to boot.
3. Type the disk password. NaranjOS boots into a text console as administrator, **without asking for any other password**.
4. If it says the system is read-only, type `mount -o remount,rw /`.
5. Change the password with `passwd <your user>` (if you do not remember your username, `ls /home`).
6. Restart with `reboot`.

**From the live session** (if the system will not even boot): start the NaranjOS USB stick, open a terminal and type the following, replacing `<partition>` with the one `lsblk -f` shows with the label `NARANJOS_CIFRADO`:

    sudo cryptsetup open /dev/<partition> naranjos
    sudo mount -o subvol=@ /dev/mapper/naranjos /mnt
    sudo chroot /mnt passwd <your user>
    sudo umount /mnt
    sudo cryptsetup close naranjos

> **Partly tested.** Reaching the rescue console with `systemd.unit=rescue.target` was tested on the author's laptop (8 December). The rest (changing the password with `passwd` and the method from the live session with `chroot`) comes from how NaranjOS installs and has not been run on a real PC. Try them calmly before you need them.

## 23. Common problems

- **Nothing opens when I press a shortcut:** open a terminal with Super + Enter and check whether the program exists with `which <program>`.
- **A red warning at the top of the screen:** there is an error in your `hyprland.lua`. The warning gives the line. Fix it; Hyprland reloads by itself when you save (or Super + Shift + R).
- **After updating, few shortcuts are left:** Super + Shift + R reloads the desktop.
- **Something broke after updating:** reboot and boot from a "Foto de NaranjOS" (section 10).
- **A program installed from Flathub does not show in the launcher:** log out and back in. Meanwhile, `flatpak run <id>`.
- **A `.deb` installed with zumo does not open:** see which library it says is missing and look for who provides it: `zumo busca <library>`.
- **Going back to the console without closing Hyprland:** Ctrl + Alt + **Fn** + F2 (on many laptops the F keys need Fn). To return: Ctrl + Alt + Fn + F1.
- **I cannot shut down from the menu:** check that polkit works with `systemctl status polkit`.
- **Bluetooth headphones do not connect or sound bad:** section 12 (`bluetoothctl list` shows the adapter; choose the A2DP profile in the mixer, Super + Ctrl + A).
- **VirtualBox says it cannot enter VMX mode:** section 20.3 (unload `kvm_intel` or `kvm_amd`).
- **No sound:** `wpctl status` should show your card. If it does not, log out and back in. Also check that it is not muted.
- **I plug in a USB device (mouse, memory stick…) and it does not work:** it is blocked for security. Super + Ctrl + U allows it; NaranjOS will remember it.
- **A public WiFi does not load its login page:** `naranjos-peel portal` (and then `naranjos-peel portal fin`).
- **The login screen does not appear or fails:** Ctrl + Alt + Fn + F2, log in there and disable it with `sudo systemctl disable greetd`.
- **A program freezes:** a notice tells you, with "See why".
- **The wallpaper does not show (virtual machine):** NaranjOS uses a no-3D alternative; if it still does not show, look at `~/.cache/naranjos/fondo.log`.
- **I want the desktop's factory settings back:** `naranjos-config-usuario --forzar` (it keeps yours as `.anterior`).

- **A Windows (NTFS) disk will not open or is read-only:** Windows left it marked "in use"; shut Windows down with Shift + Shut down or turn off "fast startup" (section 16.3).
- **I cannot print:** install the service with `zumo install naranjos-impresion` and add your printer (section 15.1). Meanwhile, save the document as a PDF and use it from another computer.
- **The computer has an NVIDIA card and the desktop is slow or has no 3D:** `naranjos-graficos` tells you which driver each card uses; if the NVIDIA has none, run `naranjos-graficos nvidia` (section 18).
- **After updating, "El kernel … aún no tiene el driver de NVIDIA" appears:** do not reboot yet and run `zumo actualiza` again later (section 18.3).
- **Steam does not open with the NVIDIA card on a laptop with two graphics cards:** section 18.4.
- **I ran out of space:** `naranjos disco` shows what takes up space; with Btrfs, `sudo btrfs filesystem usage /` tells you what is really left (section 16.5).

- **I forgot my user password:** section 19.7 (the disk password cannot be recovered).
- **The computer does not boot after an update:** "Fotos de NaranjOS" in the boot menu (section 22.4).
- **The time or the time zone is wrong:** section 14.4.
- **The touchpad scrolls the wrong way:** section 13.5.
- **I want to remove NaranjOS and get the disk back:** section 2.7.
- **I installed from the ISO and things are missing or this manual does not match:** `zumo actualiza` (section 2.8).
- **In a video call they cannot see or hear me, or I cannot share my screen:** section 15.2 (and `wpctl status` for sound).

If none of this solves the problem, tell us at https://github.com/DYeicob/naranjos-recetas/issues with your computer's model and what you see.

If your problem is not here, see *Frequently asked questions and help* on the website (https://dyeicob.github.io/naranjos-recetas/preguntas.html) and, if it is still unsolved, report it on GitHub with your computer's model (section 25). For a **security** problem, do not use a public issue: follow `SECURITY.md` in the repository.

## 24. Quick reference

### 24.1 The `naranjos` command

`naranjos` opens the menu; `naranjos <topic> …` calls each tool (Tab completes them). The main ones:

| Command | What for |
|---|---|
| `naranjos apariencia` · `tema` · `fondo` · `fuente` · `pantalla` | All the looks |
| `naranjos disposicion` · `dock` · `barras` · `escritorios` | Windows and workspaces |
| `naranjos red` · `bluetooth` · `sonido` · `energia` · `notificaciones` | Connections and power |
| `naranjos captura` · `camara` · `qr` · `recorta` · `diapos` · `dictado` | Capture, video and text |
| `naranjos reloj` · `tiempo` · `mar` · `recordatorio` | Clock, weather and sea |
| `naranjos apps` · `webapp` · `plugin` · `ia` | Applications and add-ons |
| `naranjos ssh` · `remoto` · `sincroniza` | Other computers |
| `naranjos seguridad` · `huella` · `contrasenas` | Security |
| `naranjos fotos` · `kernel` · `actualiza` | System |
| `naranjos atajos` · `ayuda` · `version` | Help |

### 24.2 Where things are

| What | Where |
|---|---|
| Your configuration | `~/.config/…` |
| NaranjOS configuration base (do not edit) | `/usr/share/naranjos/…` |
| Themes | `/usr/share/naranjos/temas` (yours: `~/.local/share/naranjos/temas`) |
| Wallpapers | `/usr/share/backgrounds/naranjos/` |
| Documentation | `/usr/share/doc/naranjos/` (`peel.md`, `traducir.md`, this manual) |
| AppImage applications | `~/Aplicaciones` |
| Screenshots and recordings | `~/Pictures/Screenshots`, `~/Videos/Recordings` |
| Wallpaper log | `~/.cache/naranjos/fondo.log` |
| Package repository | `/srv/zumo/naranjos-core` and GitHub |
| Connected disks and USB sticks | `/run/media/<user>/<name>` |
| Data of Flathub apps | `~/.var/app/` |
| Backups | Wherever you put them (another disk, section 17) |

### 24.3 Glossary

- **Super:** the Windows key.
- **Hyprland:** the tiling window manager of the desktop.
- **zumo:** the NaranjOS package manager.
- **Recipe (PKGBUILD):** the file that says how to compile and package a program.
- **Flatpak / Flathub:** a format for isolated applications and the store they are downloaded from.
- **AppImage:** an application in a single file that runs without installing.
- **System snapshot:** a Btrfs snapshot to go back.
- **Btrfs:** the NaranjOS file system; it makes snapshots possible.
- **LUKS2:** the disk encryption.
- **Secure Boot:** boot that only accepts signed code.
- **MOK:** the key of your own computer used to sign your kernel.
- **Shim:** the first program of the boot chain, signed by Microsoft.
- **Kill switch:** if the VPN drops, all Internet is cut instead of going out unprotected.
- **Captive portal:** the login page of a hotel or train WiFi.
- **peel:** the NaranjOS security centre.
- **NTFS / exFAT:** the Windows disk format / a format every system reads (USB sticks, SD cards).
- **Proton (Steam Play):** the part of Steam that runs Windows games on Linux.
- **PRIME:** how a laptop with two graphics cards uses the NVIDIA one only when you ask (`prime-run`).
- **restic:** a program for encrypted backups, with versions.
- **rsync:** copies one folder to another, bringing it up to date.
- **wheel:** the group of users who can use `sudo`.
- **Factory snapshot:** the system snapshot the installer makes at the end; `naranjos-fabrica` goes back to it.
- **Rescue mode:** booting with only an administrator console to repair the system (section 22.4).
- **Time zone:** the place in the world whose time the computer uses (`Europe/Madrid`…).

### 24.4 Other useful commands

| Command | What for |
|---|---|
| `zumo instala <name>` · `zumo busca` · `zumo quita` · `zumo actualiza` | Programs and updates (sections 8 to 10) |
| `sudo fotos …` | System snapshots (section 10) |
| `discos` · `formatea-usb` · `usb-iso` | Disks and USB sticks (section 16) |
| `restic` · `rsync` | Backups (section 17) |
| `naranjos-graficos` · `prime-run` · `nvidia-smi` | The graphics card and games (section 18) |
| `passwd` · `sudo useradd` · `sudo userdel` | Accounts (section 19) |
| `sudo naranjos-fabrica` | Reset, or leave the computer for a new owner (section 10.3) |
| `naranjos-pantalla texto 1.25` · `naranjos-apariencia animaciones no` | Bigger text, less motion (section 7.5) |
| `brightnessctl set 50%` | Brightness from the terminal (section 13.5) |

## 25. Licences and help

NaranjOS is free software made with the free software of other projects, each under its own licence. The recipes and NaranjOS tools are GPL-3.0-or-later; the artwork (logo and wallpapers) is CC BY-SA 4.0. The complete list of packages, what is not free and where the source code of each one is are in `LICENCIAS.md` (also on the website). NaranjOS comes with no warranty of any kind.

- **Website:** https://dyeicob.github.io/naranjos-recetas/
- **Code and releases:** https://github.com/DYeicob/naranjos-recetas
- **Bugs and questions:** https://github.com/DYeicob/naranjos-recetas/issues
- **Translate NaranjOS:** `/usr/share/doc/naranjos/traducir.md`
- **Frequently asked questions:** https://dyeicob.github.io/naranjos-recetas/preguntas.html
- **News:** https://dyeicob.github.io/naranjos-recetas/novedades.html
- **What works and what is missing:** https://dyeicob.github.io/naranjos-recetas/estado.html
- **Privacy (what leaves your computer):** https://dyeicob.github.io/naranjos-recetas/privacidad.html
- **Report a security problem:** `SECURITY.md` in the repository
- **Contribute (test, translate, write recipes):** `CONTRIBUTING.md` in the repository
