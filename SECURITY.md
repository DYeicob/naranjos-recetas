# Seguridad · Security

## Español

NaranjOS lleva de serie cortafuegos, antivirus, protección USB, DNS cifrado y AppArmor, y por eso nos tomamos en serio los avisos de seguridad.

**Versiones con soporte.** Es un proyecto de una sola persona y una primera versión (0.1 «Semilla»). Solo se corrige la última versión: quien ya tiene NaranjOS la recibe con `zumo actualiza`.

### Cómo avisar de un fallo de seguridad

1. **Si el fallo es grave o se puede explotar**, no lo publiques en una *issue*. Usa el aviso privado de GitHub: en la pestaña **Security** del repositorio, «Report a vulnerability» (https://github.com/DYeicob/naranjos-recetas/security/advisories/new). Si esa opción no te aparece, abre una *issue* que diga solo «Quiero avisar de un fallo de seguridad» (**sin detalles**) y te diremos cómo seguir.
2. **Si es un fallo menor o ya es público** (por ejemplo, un programa tiene un CVE publicado y NaranjOS lleva una versión antigua), abre una *issue* normal: https://github.com/DYeicob/naranjos-recetas/issues
3. Incluye, si puedes: la versión de NaranjOS y del paquete afectado (`zumo busca <nombre>`), cómo reproducirlo y qué efecto tiene.

### Qué esperar

Es un proyecto sin equipo ni presupuesto: no podemos prometer plazos, pero leemos todos los avisos, te diremos si lo hemos reproducido y, cuando haya arreglo, saldrá por `zumo actualiza` y quedará anotado en las [novedades](https://dyeicob.github.io/naranjos-recetas/novedades.html). Nadie recibe dinero por avisar ni se paga nada por hacerlo (no hay programa de recompensas).

### Dónde está lo que protege a los paquetes

- Todos los paquetes del repositorio van **firmados** con la clave `24D2 0F18 D4A5 1E6B 5222 A5A2 FCCC 1B88 ED99 63AD` («NaranjOS Packager (Yeicob)»); la clave pública está en [`claves/naranjos-packager.asc`](claves/naranjos-packager.asc) y también en los keyservers `keyserver.ubuntu.com` y `keys.openpgp.org` (bájala de ahí y compara la huella: así no dependes del mismo sitio que la ISO).
- La imagen ISO se publica con su suma `.sha256` y la firma `.sha256.asc`. Cómo comprobarlas: apartado 2.2 del [manual](https://dyeicob.github.io/naranjos-recetas/manual.html).
- El código fuente de cada paquete se publica junto a él (Release `naranjos-fuentes`).

Si ves que algo de esto no cuadra (una firma que no verifica, un paquete que no coincide con su receta), es un aviso de seguridad: cuéntanoslo por el canal privado.

## English

NaranjOS ships with a firewall, antivirus, USB protection, encrypted DNS and AppArmor, so we take security reports seriously.

**Supported versions.** This is a one-person project and a first release (0.1 "Semilla"). Only the latest version is fixed: anyone who already has NaranjOS gets it with `zumo actualiza`.

### How to report a security problem

1. **If the problem is serious or exploitable**, do not post it in an issue. Use GitHub's private report: on the repository's **Security** tab, "Report a vulnerability" (https://github.com/DYeicob/naranjos-recetas/security/advisories/new). If that option does not appear, open an issue that says only "I want to report a security problem" (**no details**) and we will tell you how to continue.
2. **If it is minor or already public** (for example, a program has a published CVE and NaranjOS ships an old version), open a normal issue: https://github.com/DYeicob/naranjos-recetas/issues
3. If you can, include: the NaranjOS version and the affected package version (`zumo busca <name>`), how to reproduce it and what effect it has.

### What to expect

This is a project with no team and no budget: we cannot promise deadlines, but we read every report, will tell you whether we reproduced it and, when there is a fix, it will arrive through `zumo actualiza` and be noted in the [news](https://dyeicob.github.io/naranjos-recetas/novedades.html). Nobody is paid for reporting (there is no bounty programme).

### What protects the packages

- Every package in the repository is **signed** with the key `24D2 0F18 D4A5 1E6B 5222 A5A2 FCCC 1B88 ED99 63AD` ("NaranjOS Packager (Yeicob)"); the public key is in [`claves/naranjos-packager.asc`](claves/naranjos-packager.asc) and also on the `keyserver.ubuntu.com` and `keys.openpgp.org` keyservers (download it from there and compare the fingerprint, so you do not depend on the same place as the ISO).
- The ISO image is published with its `.sha256` sum and the `.sha256.asc` signature. How to check them: section 2.2 of the [manual](https://dyeicob.github.io/naranjos-recetas/manual-en.html).
- The source code of each package is published next to it (the `naranjos-fuentes` Release).

If something here does not add up (a signature that does not verify, a package that does not match its recipe), that is a security report: tell us through the private channel.
