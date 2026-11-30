#!/usr/bin/env python3
"""Genera guion_y_publicacion.docx desde un JSON (formato de docx_a_json.py).
Uso: python3 mk_docx.py datos.json salida.docx
Formato idéntico al de los 50+ Word ya entregados (Calibri 11, tablas 'Light Grid Accent 1')."""
import sys, json, docx
from docx.shared import Pt, Emu
d = json.load(open(sys.argv[1]))
doc = docx.Document()
sec = doc.sections[0]
sec.page_width, sec.page_height, sec.left_margin, sec.right_margin = Emu(7772400), Emu(10058400), Emu(720090), Emu(720090)
doc.styles['Normal'].font.name = 'Calibri'; doc.styles['Normal'].font.size = Pt(11)
doc.add_paragraph(d["titulo"], style='Title')
doc.add_paragraph(d["subtitulo"])
doc.add_heading("1. Ficha del video", 1)
t = doc.add_table(rows=0, cols=2); t.style = 'Light Grid Accent 1'
for a, b in d["ficha"]:
    r = t.add_row().cells; r[0].text = a; r[1].text = b
doc.add_heading("2. Guion por planos", 1)
for p in d["planos"]:
    doc.add_heading(f'{p["id"]} — {p["nombre"]}', 2)
    for k in ("Visual", "Cámara", "Eventos sincronizados", "Sonido"):
        if k in p:
            para = doc.add_paragraph(); para.add_run(k + ": ").bold = True; para.add_run(p[k])
doc.add_heading("3. Guion de voz (locución)", 1)
doc.add_paragraph(d["voz_intro"])
t = doc.add_table(rows=1, cols=4); t.style = 'Light Grid Accent 1'
for i, h in enumerate(("Plano", "Tiempo", "Texto", "Duración est.")): t.rows[0].cells[i].text = h
for row in d["voz"]:
    c = t.add_row().cells
    for i, v in enumerate(row): c[i].text = v
doc.add_paragraph(d["voz_nota"])
doc.add_paragraph("Texto continuo para copiar:")
doc.add_paragraph(d.get("voz_continuo") or " ".join(r[2] for r in d["voz"]))
doc.add_heading("4. Dirección de audio", 1)
for a in d["audio"]: doc.add_paragraph(a, style='List Bullet')
doc.add_heading("5. Publicación", 1)
for red, campos in d["publicacion"].items():
    doc.add_heading(red, 2)
    for k, v in campos.items():
        para = doc.add_paragraph(); para.add_run(k + ": ").bold = True; para.add_run(v)
doc.add_heading("Consejos", 2)
for c in d["consejos"]: doc.add_paragraph(c, style='List Bullet')
doc.add_heading("6. Verificación de datos y fuentes", 1)
for v in d["verificacion"]: doc.add_paragraph(v, style='List Bullet')
doc.add_paragraph(d["fuentes"])
doc.save(sys.argv[2]); print("ok", sys.argv[2])
