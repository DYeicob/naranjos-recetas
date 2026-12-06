#!/usr/bin/python3
# NaranjOS: texto de ayuda de xdg-utils a partir de desc/*.xml, sin xmlto ni lynx (que NaranjOS no tiene).
# Salida con el mismo esquema que deja xmlto: "Name", "Synopsis", "Description"…; el awk de xdg-utils la incrusta en cada script.
import re, sys, textwrap
import xml.etree.ElementTree as ET

W = 78

def un(s):
    return re.sub(r'\s+', ' ', s).strip()

def uno(c):
    # un elemento en línea
    if c.tag == 'citerefentry':
        x = inl(c.find('refentrytitle')) + '(' + inl(c.find('manvolnum')) + ')'
    else:
        x = inl(c)
    if c.tag == 'quote':
        x = '"' + x + '"'
    elif c.tag == 'ulink':
        x += ' (' + c.get('url', '') + ')'
    return x

def inl(e):
    s = e.text or ''
    for c in e:
        if c.tag != 'programlisting':
            s += uno(c)
        s += c.tail or ''
    return s

def syn(e):
    if e.tag == 'group':
        s = ' | '.join(syn(c) for c in e)
        return ('{ %s }' if e.get('choice') == 'req' else '[ %s ]') % s
    if e.tag == 'arg':
        s = un(inl(e))
        return '[%s]' % s if e.get('choice') == 'opt' else s
    return un(inl(e))

def fill(s, ind):
    s = un(s)
    if not s:
        return []
    return textwrap.wrap(s, W, initial_indent=' ' * ind, subsequent_indent=' ' * ind)

def listado(k, ind):
    ls = (k.text or '').strip('\n').rstrip().split('\n')
    return [(' ' * (ind + 4) + l.rstrip()) if l.strip() else '' for l in ls]

def parrafo(c, out, ind):
    cur = c.text or ''
    for k in c:
        if k.tag == 'programlisting':
            out += fill(cur, ind) + ([''] if un(cur) else []) + listado(k, ind) + ['']
            cur = k.tail or ''
        else:
            cur += uno(k) + (k.tail or '')
    r = fill(cur, ind)
    if r:
        out += r + ['']

def bloques(e, out, ind):
    for c in e:
        t = c.tag
        if t in ('para', 'simpara'):
            parrafo(c, out, ind)
        elif t == 'programlisting':
            out += listado(c, ind) + ['']
        elif t == 'variablelist':
            for v in c.findall('varlistentry'):
                out += fill(', '.join(un(inl(x)) for x in v.findall('term')), ind) + ['']
                bloques(v.find('listitem'), out, ind + 4)
        elif t == 'itemizedlist':
            for li in c.findall('listitem'):
                tmp = []
                bloques(li, tmp, ind + 2)
                while tmp and not tmp[-1]:
                    tmp.pop()
                if tmp:
                    tmp[0] = ' ' * ind + '* ' + tmp[0][ind + 2:]
                    out += tmp + ['']
        elif t != 'title':
            out += fill(inl(c), ind) + ['']

root = ET.parse(sys.argv[1]).getroot()
nd = root.find('refnamediv')
nombre = un(inl(nd.find('refname')))
objeto = un(inl(nd.find('refpurpose')))
out = ['Name', '', nombre + ' - ' + objeto, '']
sd = root.find('refsynopsisdiv')
if sd is not None:
    out += ['Synopsis', '']
    for cs in sd.findall('cmdsynopsis'):
        out += textwrap.wrap(' '.join(syn(x) for x in cs), W, subsequent_indent='    ') + ['']
for s in root.findall('refsect1'):
    out += [un(s.findtext('title')), '']
    bloques(s, out, 0)
sys.stdout.write('\n'.join(out).rstrip('\n') + '\n')
