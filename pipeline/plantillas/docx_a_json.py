#!/usr/bin/env python3
"""Extrae de un guion_y_publicacion.docx existente el JSON que usa mk_docx.py.
Uso: python3 docx_a_json.py guion_y_publicacion.docx salida.json
Sirve para regenerar o corregir cualquier Word anterior (el repo guarda todos)."""
import sys, json, re, docx
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph
from docx.table import Table

d = docx.Document(sys.argv[1])
out = {"titulo": "", "subtitulo": "", "ficha": [], "planos": [], "voz_intro": "", "voz": [],
       "voz_nota": "", "audio": [], "publicacion": {}, "consejos": [], "verificacion": [], "fuentes": ""}
sec = None; red = None; tab = 0; plano = None
for ch in d.element.body.iterchildren():
    if ch.tag == qn('w:tbl'):
        t = Table(ch, d)
        rows = [[c.text for c in r.cells] for r in t.rows]
        if tab == 0: out["ficha"] = rows
        else: out["voz"] = rows[1:]
        tab += 1; continue
    if ch.tag != qn('w:p'): continue
    p = Paragraph(ch, d); tx = p.text.strip(); st = p.style.name
    if not tx: continue
    if st == 'Title': out["titulo"] = tx
    elif st == 'Heading 1': sec = tx; red = None
    elif st == 'Heading 2':
        if sec.startswith('2.'):
            m = re.match(r'(P\d+ · [^—]+?) — (.*)', tx)
            plano = {"id": m.group(1), "nombre": m.group(2)}; out["planos"].append(plano)
        else:
            red = tx
            if red != 'Consejos': out["publicacion"][red] = {}
    elif sec is None: out["subtitulo"] = tx
    elif sec.startswith('2.'):
        k, v = tx.split(': ', 1); plano[k] = v
    elif sec.startswith('3.'):
        if tx.startswith('Ritmo'): out["voz_intro"] = tx
        elif tx.startswith('Duraciones'): out["voz_nota"] = tx
        elif tx.startswith('Texto continuo'): pass
        else: out["voz_continuo"] = tx
    elif sec.startswith('4.'): out["audio"].append(tx)
    elif sec.startswith('5.'):
        if red and red != 'Consejos' and ': ' in tx: k, v = tx.split(': ', 1); out["publicacion"][red][k] = v
        elif red == 'Consejos': out["consejos"].append(tx)
    elif sec.startswith('6.'):
        if tx.startswith('Fuentes:'): out["fuentes"] = tx
        else: out["verificacion"].append(tx)
json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print("ok", sys.argv[2])
