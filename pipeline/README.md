# Pipeline de producción de DatoPixel (respaldo completo)

Esta carpeta guarda **todo lo necesario para producir y publicar un video** si el entorno de trabajo se pierde otra vez
(pasó el 30/11/2026: se perdieron el motor de animación, la voz, los scripts y las plantillas).

## Contenido
| Carpeta / archivo | Qué es |
|---|---|
| `ESPECIFICACION.md` | Reglas de contenido, formato de salida, estructura del Word, horarios, publicación (YouTube/TikTok/Instagram), trampas conocidas. **Leer primero.** |
| `restaurar.sh` | Prepara un contenedor nuevo: baja el modelo de voz y prueba motor y voz. |
| `respaldo.sh` | Copia los scripts del video en curso al repo y hace commit/push. **Ejecutar al terminar cada video.** |
| `src/engine.py` | Motor 3D low-poly por software (numpy). |
| `src/scenes_base.py` | Ayudantes de escenas (box, ball, astronaut, logo, escena 7 de cierre…). |
| `src/render.py` | Renderiza escenas (`scene k`), vistas previas (`preview`) y une (`concat`). |
| `src/kokoro_es.py` | Voz Kokoro `em_santa` con conversor de texto a fonemas propio (sin espeak/PyPI). |
| `src/audio.py` | Música lo-fi y efectos a −31 LUFS. |
| `src/mk_final.py` | Mezcla voz + música, subtítulos karaoke y entrega el MP4 final. |
| `plantillas/mk_docx.py`, `docx_a_json.py` | Generador del Word `guion_y_publicacion.docx` desde JSON, y extractor de JSON desde un Word existente. |
| `plantillas/mk_cover.py` | Generador de portadas 1080x1920. |
| `ejemplos/` | Escenas, planos y JSON de ejemplos reales (`apolo15/`, `relatividad_oro.json`). |
| `referencias/` | Material del usuario que define el estilo (guion de prompts original, logo, ejemplo de portadas, video de referencia con subtítulos, Word de ejemplo). |

Scripts de publicación y registro (fuera de esta carpeta): `scripts/publicacion.py`, `docs/registro-decisiones.md`,
`docs/analisis-metricas-y-monetizacion.md`.

## Restaurar en un entorno nuevo
1. `git clone https://github.com/Bmoralesyez/datopixel && cd datopixel`
2. `bash pipeline/restaurar.sh` (modelo de voz ≈325 MB desde GitHub; requiere numpy, onnxruntime, Pillow, python-docx, ffmpeg y la fuente Poppins).
3. Crear `~/work/<pre>/` con `<pre>scenes.py` (ver `ejemplos/apolo15/apscenes.py`) y `<pre>_planos.json`.

## Flujo de un video (resumen; detalle en ESPECIFICACION.md)
```
cd ~/work/<pre>; export PYTHONPATH=<repo>/pipeline/src
python3 $S/render.py <pre>scenes preview k t1,t2,t3     # revisar planos 1..6 (0 = cierre)
for k in 1 2 3 4 5 6 0; do python3 $S/render.py <pre>scenes scene $k & done; wait
python3 $S/render.py <pre>scenes concat                  # -> <pre>_video.mp4 (65 s)
python3 $S/mk_final.py <pre> <pre>_video.mp4 <pre>_planos.json   # voz + música + subtítulos
python3 pipeline/plantillas/mk_docx.py datos.json guion_y_publicacion.docx
# portadas con plantillas/mk_cover.py (fotogramas del video SIN subtítulos: <pre>_video.mp4)
# carpeta en DatoPixel/, push, programar YouTube/TikTok/Instagram, registro, respaldo.sh
```

## Nota sobre la reconstrucción (30/11/2026)
Motor, voz, audio y ensamblado se **reescribieron** (los originales `engine4.py`, `mk_voice2.py`, `audio_*.py`, etc. se perdieron).
Los videos anteriores se hicieron con las versiones originales; el estilo es equivalente pero no idéntico (sombreado plano, mismos
colores y composición; la voz es la misma `em_santa` pero con otro conversor de fonemas, por lo que la dicción puede variar un poco).
