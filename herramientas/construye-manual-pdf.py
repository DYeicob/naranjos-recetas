#!/usr/bin/env python3
# NaranjOS · construye el manual en PDF (portada, índice, capítulos) con WeasyPrint
#   python3 herramientas/construye-manual-pdf.py es     →  docs/naranjos-manual.pdf
#   python3 herramientas/construye-manual-pdf.py en     →  docs/naranjos-manual-en.pdf
# Parte de naranjos-escritorio/manual.md (o manual-en.md) y de las fuentes y el logo de docs/.
# Necesita python-markdown y weasyprint (en NaranjOS no están: el PDF ya hecho va dentro del repositorio).
import pathlib, re, sys, html
import markdown

R = pathlib.Path(".")
D = R / "docs"
IDIOMAS = {
    "es": dict(md="naranjos-escritorio/manual.md", pdf="naranjos-manual.pdf", titulo="Manual de NaranjOS", sub="La guía completa: instalar, usar y entender tu sistema",
               version="NaranjOS 0.1 «Semilla»", indice="Índice", pie="Manual de NaranjOS", fecha="14 de diciembre de 2026", web="dyeicob.github.io/naranjos-recetas",
               licencia="NaranjOS es software libre. Código en github.com/DYeicob/naranjos-recetas · Arte CC BY-SA 4.0 · Sin garantía.", pag="Página"),
    "en": dict(md="naranjos-escritorio/manual-en.md", pdf="naranjos-manual-en.pdf", titulo="NaranjOS Manual", sub="The complete guide: install, use and understand your system",
               version="NaranjOS 0.1 “Semilla”", indice="Contents", pie="NaranjOS Manual", fecha="14 December 2026", web="dyeicob.github.io/naranjos-recetas",
               licencia="NaranjOS is free software. Code at github.com/DYeicob/naranjos-recetas · Artwork CC BY-SA 4.0 · No warranty.", pag="Page"),
}

CSS = r"""
:root { --carbon: #17130f; --capa: #221b15; --naranja: #ff8700; --naranja-osc: #c9420c; --cla: #ffb02e; --crema: #fffaf3; --texto: #2a211a; --apagado: #7d6e60; --linea: #eadbc8; }

@page { size: A4; margin: 22mm 18mm 22mm 18mm; background: var(--crema);
  @top-left { content: string(capitulo); font: 500 8.5pt "Bricolage NaranjOS", sans-serif; color: var(--apagado); }
  @top-right { content: "NaranjOS"; font: 700 8.5pt "Bricolage NaranjOS", sans-serif; color: var(--naranja-osc); }
  @bottom-left { content: "%(pie)s · %(version)s"; font: 400 8pt "Bricolage NaranjOS", sans-serif; color: var(--apagado); }
  @bottom-right { content: counter(page); font: 600 9pt "Bricolage NaranjOS", sans-serif; color: var(--naranja-osc); } }
@page portada { margin: 0; background: var(--carbon); @top-left { content: none; } @top-right { content: none; } @bottom-left { content: none; } @bottom-right { content: none; } }
@page indice { @top-left { content: none; } }

html { font: 400 10pt/1.55 "Bricolage NaranjOS", "DejaVu Sans", sans-serif; color: var(--texto); }
body { margin: 0; }

/* portada */
.portada { page: portada; height: 297mm; width: 210mm; box-sizing: border-box; padding: 38mm 24mm 24mm; color: #f4ede4; position: relative; page-break-after: always; }
.portada .logo { width: 62mm; height: 62mm; display: block; margin: 0 0 16mm; }
.portada .marca { font: 800 54pt/1 "Bricolage NaranjOS", sans-serif; letter-spacing: -.02em; margin: 0; color: #f4ede4; }
.portada .marca span { color: var(--naranja); }
.portada h1 { font: 600 24pt/1.15 "Bricolage NaranjOS", sans-serif; margin: 8mm 0 3mm; color: var(--cla); border: 0; padding: 0; }
.portada .sub { font: 400 13pt/1.4 "Bricolage NaranjOS", sans-serif; color: #cdbfb0; max-width: 130mm; margin: 0; }
.portada .barra { width: 38mm; height: 3mm; background: var(--naranja); border-radius: 2mm; margin: 12mm 0 0; }
.portada .pie { position: absolute; left: 24mm; right: 24mm; bottom: 22mm; font: 400 9pt/1.5 "Bricolage NaranjOS", sans-serif; color: #a99c8e; }
.portada .pie b { color: var(--cla); font-weight: 600; }

/* índice */
.indice { page: indice; page-break-after: always; }
.indice h2.t { font: 800 26pt "Bricolage NaranjOS", sans-serif; color: var(--naranja-osc); margin: 0 0 8mm; string-set: capitulo ""; border: 0; }
.indice ol { list-style: none; margin: 0; padding: 0; }
.indice li { margin: 0; padding: 0; }
.indice li.n1 { font: 700 10.5pt "Bricolage NaranjOS", sans-serif; margin-top: 3.2mm; }
.indice li.n2 { font: 400 9.5pt "Bricolage NaranjOS", sans-serif; margin-left: 7mm; color: #4a3d31; }
.indice a { color: inherit; text-decoration: none; display: block; }
.indice a::after { content: leader(". ") target-counter(attr(href), page); color: var(--naranja-osc); font-weight: 600; }

/* capítulos */
h1 { font: 800 28pt "Bricolage NaranjOS", sans-serif; color: var(--naranja-osc); margin: 0 0 5mm; }
h2 { font: 800 19pt/1.2 "Bricolage NaranjOS", sans-serif; color: var(--naranja-osc); margin: 0 0 4mm; padding-top: 2mm; border-top: 1.2mm solid var(--naranja); page-break-before: always; string-set: capitulo content(); }
h2:first-of-type { page-break-before: avoid; }
h3 { font: 700 12.5pt/1.25 "Bricolage NaranjOS", sans-serif; color: var(--carbon); margin: 7mm 0 2mm; page-break-after: avoid; }
h3::before { content: ""; display: inline-block; width: 2.4mm; height: 2.4mm; background: var(--naranja); border-radius: 50%%; margin-right: 2mm; vertical-align: .1em; }
p { margin: 0 0 3mm; orphans: 3; widows: 3; }
ul, ol { margin: 0 0 3.5mm; padding-left: 6mm; }
li { margin: 0 0 1.4mm; }
li::marker { color: var(--naranja-osc); }
a { color: var(--naranja-osc); text-decoration: none; overflow-wrap: anywhere; }
strong { font-weight: 700; }
hr { border: 0; border-top: .4mm solid var(--linea); margin: 6mm 0; }

code { font: 400 8.6pt "JetBrains Mono", "DejaVu Sans Mono", monospace; background: #f6e9d8; color: #7a2d0a; padding: .3mm 1.1mm; border-radius: 1mm; overflow-wrap: anywhere; }
pre { background: var(--capa); color: #f4ede4; border-left: 1.6mm solid var(--naranja); border-radius: 1.5mm; padding: 3mm 4mm; margin: 0 0 4mm; font: 400 8.4pt/1.5 "JetBrains Mono", "DejaVu Sans Mono", monospace; white-space: pre-wrap; overflow-wrap: anywhere; page-break-inside: avoid; }
pre code { background: none; color: inherit; padding: 0; font: inherit; border-radius: 0; }

blockquote { margin: 0 0 4mm; padding: 3mm 4.5mm; background: #fff1de; border-left: 1.6mm solid var(--naranja); border-radius: 0 1.5mm 1.5mm 0; page-break-inside: avoid; }
blockquote p:last-child { margin-bottom: 0; }

table { width: 100%%; border-collapse: collapse; margin: 0 0 4.5mm; font-size: 9pt; page-break-inside: auto; }
thead { display: table-header-group; }
tr { page-break-inside: avoid; }
th { background: var(--carbon); color: var(--cla); font: 700 8.8pt "Bricolage NaranjOS", sans-serif; text-align: left; padding: 2mm 2.6mm; }
td { padding: 1.15mm 2.6mm; border-bottom: .3mm solid var(--linea); vertical-align: top; }
tbody tr:nth-child(even) td { background: #fdf3e6; }
td:first-child { white-space: normal; }
"""


def prepara_fuentes():
    """Bricolage es una fuente variable (un solo fichero para todos los pesos): se sacan ficheros fijos por peso y se le dicen a
    fontconfig (WeasyPrint las busca por nombre: «Bricolage NaranjOS» y «JetBrains Mono»). Hay que hacerlo antes de importar WeasyPrint."""
    import os, tempfile
    from fontTools.ttLib import TTFont
    from fontTools.varLib import instancer
    d = pathlib.Path(tempfile.mkdtemp(prefix="naranjos-fuentes-"))
    nombres = {400: "Regular", 600: "SemiBold", 700: "Bold", 800: "ExtraBold"}
    for peso, estilo in nombres.items():
        g = instancer.instantiateVariableFont(TTFont(D / "fuentes" / "bricolage.woff2"), {"opsz": 14, "wght": peso, "wdth": 100})
        g.flavor = None
        n = g["name"]
        for rec in list(n.names):
            if rec.nameID in (1, 2, 3, 4, 6, 16, 17, 21, 22, 25):
                n.removeNames(nameID=rec.nameID)
        fam = "Bricolage NaranjOS" if peso in (400, 700) else "Bricolage NaranjOS %s" % estilo
        sub = "Bold" if peso == 700 else "Regular"
        n.setName(fam, 1, 3, 1, 0x409); n.setName(sub, 2, 3, 1, 0x409)
        n.setName("%s %s" % (fam, sub), 4, 3, 1, 0x409); n.setName("BricolageNaranjOS-%s" % estilo, 6, 3, 1, 0x409)
        g["OS/2"].usWeightClass = peso
        g.save(str(d / ("Bricolage-%s.ttf" % estilo)))
    m = TTFont(D / "fuentes" / "jetbrains-mono.woff2"); m.flavor = None; m.save(str(d / "JetBrainsMono.ttf"))
    conf = d / "fonts.conf"
    conf.write_text('<?xml version="1.0"?><fontconfig><include ignore_missing="yes">/etc/fonts/fonts.conf</include><dir>%s</dir><cachedir>%s</cachedir></fontconfig>' % (d, d / "cache"))
    os.environ["FONTCONFIG_FILE"] = str(conf)


def construye(lang):
    c = IDIOMAS[lang]
    md = (R / c["md"]).read_text()
    # el título del manual lo pone la portada
    md = re.sub(r"\A# .*\n", "", md, count=1)
    cuerpo = markdown.markdown(md, extensions=["tables", "fenced_code", "toc", "sane_lists"])
    # índice: h2 y h3 con id (los pone la extensión toc)
    items = re.findall(r'<h([23]) id="([^"]+)">(.*?)</h\1>', cuerpo, flags=re.S)
    li = []
    for n, ident, txt in items:
        limpio = re.sub(r"<[^>]+>", "", txt)
        li.append('<li class="n%s"><a href="#%s">%s</a></li>' % ("1" if n == "2" else "2", ident, limpio))
    logo = (D / "img" / "logo-512.png").resolve().as_uri()
    portada = """<section class="portada"><img class="logo" src="%s" alt="">
<p class="marca">Naranj<span>OS</span></p><h1>%s</h1><p class="sub">%s</p><div class="barra"></div>
<p class="pie"><b>%s</b> · %s<br>%s<br>%s</p></section>""" % (logo, html.escape(c["titulo"]), html.escape(c["sub"]), html.escape(c["version"]), html.escape(c["fecha"]),
                                                              html.escape(c["web"]), html.escape(c["licencia"]))
    indice = '<section class="indice"><h2 class="t">%s</h2><ol>%s</ol></section>' % (html.escape(c["indice"]), "\n".join(li))
    doc = '<!DOCTYPE html><html lang="%s"><head><meta charset="utf-8"><title>%s</title></head><body>%s%s<main>%s</main></body></html>' % (
        lang, html.escape(c["titulo"]), portada, indice, cuerpo)
    css = CSS % dict(pie=c["pie"], version=c["version"])
    from weasyprint import CSS as WCSS, HTML
    HTML(string=doc, base_url=str(R.resolve()) + "/").write_pdf(str(D / c["pdf"]), stylesheets=[WCSS(string=css)])
    print("pdf: docs/%s" % c["pdf"])


prepara_fuentes()
for l in (sys.argv[1:] or ["es"]):
    if l not in IDIOMAS:
        sys.exit("idioma: es o en")
    construye(l)
