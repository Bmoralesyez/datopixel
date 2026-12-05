# Especificación del pipeline DatoPixel

## 1. Canal y objetivo
Cuenta "DatoPixel" (TikTok @datopixel3d, Instagram datopixel3d, YouTube @DatoPixel3D). Shorts/reels de ciencia, historia, tecnología
y curiosidades, animados low-poly con narración, generados con IA para difundir conocimiento. Objetivo a largo plazo: monetizar
(ver `docs/analisis-metricas-y-monetizacion.md`). Idioma: español latino neutro. El usuario escribe "Continúa" / "Próximo video":
Claude elige el tema y hace todo sin más preguntas.

## 2. Entregables por video
1. `video.mp4` vertical 9:16 (1080x1920), ≈65 s (7 planos: 6×10 s + cierre de 5 s; admite 45 s–1:30), ≤30 MiB, voz masculina `em_santa`
   (Kokoro, es-419), subtítulos karaoke (blanco con contorno, palabra activa en caja roja), cama sonora suave a −31 LUFS, **sin texto dentro de la animación**.
2. `guion_y_publicacion.docx`: ficha, guion por planos, voz, dirección de audio, textos por red (TikTok/Shorts/Reels: título, descripción,
   hashtags, tags de YouTube, primer comentario), consejos y **verificación de datos con fuentes citadas** (decir con honestidad qué es débil).
3. `portada_A.png` y `portada_B.png` (1080x1920): fotograma de la animación + pregunta dorada inclinada con contorno oscuro + emojis + wordmark DATOPIXEL.
4. `publicacion.md` (estado por red, IDs). Sin SRT. Debe haber un plano de ejemplo del fenómeno, de preferencia al inicio. Isotipo DatoPixel: signo de
   interrogación voxel low-poly con bola azul (escena de cierre `scene7`).
Ubicación: `DatoPixel/<tema> - dd-mm-aaaa/` (fecha de creación). Prefijo "SUBIDO - " solo cuando las 3 redes estén publicadas (`scripts/publicacion.py marcar --aplicar`).

## 3. Reglas de contenido
- Antes de elegir tema: listar carpetas de `DatoPixel/` (incl. "SUBIDO - "), `docs/registro-decisiones.md` y el doc de métricas. **No repetir** salvo "parte 2" explícita.
- Verificar cifras en fuentes confiables y citarlas en el Word; si la verificación es débil (fuente secundaria, cifra de una marca), decirlo en el Word y al usuario.
- Gancho en los primeros 3 s con un caso concreto; "Mándaselo a…" con una persona/afición concreta; "activar notificaciones" solo en YouTube.
- Mezcla: deporte/vehículos ≈1 de cada 3; 2–3 por semana de historia/videojuegos; 2–3 de astronomía; ≥1 "parte 2" por semana.
- Prueba de actualidad (desde 28/11): tema de los últimos 7–10 días con varias fuentes, citando fecha y fuente; va como **tercer video extra a las 16:00** sin reemplazar nada. Evaluar el 8/12.
- Números en palabras en el texto de voz.

## 4. Horarios
2 videos normales por día a las 14:00 y 18:00 (hora de Santiago, UTC−3 hasta ≈abril; luego UTC−4: 14:00 = 18:00Z), fines de semana incluidos, más el extra de actualidad a las 16:00.
Nunca dos en la misma hora; nada a las 10:00. 14:00 para lo más fuerte (actualidad, deporte, partes 2); 18:00 historia/ingeniería/videojuegos.
Calendario y estado en `docs/registro-decisiones.md` y `docs/estado-publicacion.md`.

## 5. Producción (técnica)
**Motor** (`src/engine.py`): rasterizador por software (numpy), 540x960 interno, 15 FPS, sombreado plano, escalado a 1080x1920 y 30 fps al codificar.
API: `Mesh` (`box`, `uv_sphere`, `cylinder`, `plane_grid`, `.transformed(M,pos,scale)`), `Raster.mesh(mesh,color,emissive,spec)`, `Raster.billboard(pos,size,col0_255,soft,alpha)`,
`set_cam(pos,tgt,roll,fov)`, `set_light`, `finish(R,bloom)`, `rotmat`, `sstep`, `lerp`, `gradient_bg`, `starfield`. Cámara mira a −z, +x derecha; a distancia 11 y fov 52 el semiancho visible ≈ ±3,0 (mantener objetos en ±2,2).
**Escenas** (`<pre>scenes.py`): `from scenes_base import *`; funciones `scene1..scene7(t)` que devuelven `finish(R, bloom=...)`; `SCENES=[(scene1,10.0),…,(scene7,5.0)]`; `scene7` = cierre común.
Ayudantes: `box(R,c,half,col,em,M)`, `ball`, `cyl`, `cone`, `astronaut`, `moon_ground`, `logo`. Evitar medidas cero (el helper ya fuerza 1e-3).
**Render**: `render.py <pre>scenes scene k` para k=1..6 y 0 (cierre) en paralelo (~1,5 min); `concat` une **en el orden 1,2,3,4,5,6,0** (nunca 1..7).
**Voz** (`src/kokoro_es.py`): Kokoro v1.0 ONNX (`kokoro-v1.0.onnx`, `voices-v1.0.bin`, release `model-files-v1.0` de thewh1teagle/kokoro-onnx en GitHub), voz `em_santa`.
El texto pasa por un conversor propio a fonemas (`g2p_es`, español latino con seseo). Ajuste del 5/12/2026 (la voz sonaba robótica y con acentos raros): la marca de acento `ˈ` va justo antes de la vocal tónica (convención espeak: `kwaɾˈenta`), no antes de la sílaba; las palabras átonas (artículos, preposiciones, `ha`, `hay`…) no llevan acento; `b d g` iniciales tras vocal se suavizan entre palabras (`la ðˈia`); diccionario `NOMBRES` en `kokoro_es.py` con la pronunciación de nombres propios y extranjerismos (Kipchoge, Duplantis, Železný, Uppsala…): al usar un nombre nuevo, añadirlo ahí; pausa de 0,26 s entre oraciones.
**Planos de voz** (`<pre>_planos.json`): `[[offset, ventana, texto],…]` offsets 0,10,…,60; ventanas 9,4 (último 4,6). `mk_final.py` imprime velocidad por plano:
≤1,1 correcto; ≥1,15 acortar el texto y repetir. Escribir el JSON con Python (`json.dump`), nunca con heredoc de shell.
**Audio** (`src/audio.py`): progresión Am7–Fmaj7–Cmaj7–G7, pad + bajo + piano eléctrico suave, percusión ligera, corte cada 10 s con swell y golpe grave; −31 LUFS; voz a −22,5 LUFS.
**Subtítulos**: se dibujan con PIL (Poppins Bold) como capas PNG, tiempos por palabra proporcionales a la longitud; caja roja en la palabra activa. Revisar que no tapen lo importante.
**Salida**: `<pre>_k_final_subtitulado_ligero.mp4`; verificar `ffmpeg -v error -i f -f null -`.
**Portadas**: `plantillas/mk_cover.py` `cover(frame, [l1,l2], [emoji1,emoji2], out, angle, size, y0)`; fotogramas de `<pre>_video.mp4` (sin subtítulos); y0≈90–250 arriba, ≈1200 tercio inferior; revisar a ojo recortes.
**Word**: `plantillas/mk_docx.py datos.json salida.docx`. Para partir de un Word anterior: `docx_a_json.py`. Revisar siempre títulos, "Fuentes:" y palabras del video anterior.
Prefijos de video ya usados: bq sx lj es eu tt fb ec fr ap er sk at pb sm up pl ol gs mo sv pg vy gv am bh sw rl; la reconstrucción usó `ap` (Apolo 15, ya reutilizado: elegir otro prefijo nuevo, p. ej. `ma`).

## 6. Publicación
Paso 0: subir la carpeta al repo (URL raw con `%20`: `https://raw.githubusercontent.com/Bmoralesyez/datopixel/main/DatoPixel/<carpeta>/video.mp4`).
- **YouTube** (Zapier `execute_zapier_write_action`, `selected_api=YouTubeV4CLIAPI`, `action=upload_video`, `tool_name=youtube_upload_video`): `title`, `description`, `tags` (lista), `video`, `thumbnail`, `privacy_status=private`, `publish_at` ISO con zona, `category_id="27"`, `default_language="es"`, `default_audio_language="es"`, `made_for_kids=false`, `notify_subscribers=false`. Uno a la vez, ≥2 min entre subidas. Reprogramar: `action=_zap_raw_request`, `tool_name=youtube_make_api_mutating_request`, PUT `https://www.googleapis.com/youtube/v3/videos?part=status` con cuerpo `{"id","status":{"privacyStatus":"private","publishAt","selfDeclaredMadeForKids":false,"embeddable":true,"publicStatsViewable":true,"license":"youtube"}}`. (Prueba Pro de Zapier termina el 4/12/2026.)
- **TikTok / Instagram** (Zernio): cuentas TikTok `6aff9d0254a219ecc6da2783`, Instagram `6aff9d193c3ddd4c422c5700`. `posts_create(platform, account_id, content, media_urls, schedule_minutes=10000)` y luego `posts_update(post_id, scheduled_for=ISO UTC)`; verificar con `posts_get`. TikTok: título + descripción + hashtags; Instagram: descripción + línea en blanco + hashtags.
- **Primer comentario de Instagram**: Windsor.ai (`execute_action`, conector `instagram`, cuenta `17841437152654574`, `create_comment` con `media_id` y `message`), un llamado a la vez y solo cuando el Reel ya es público (`media_id` vía `get_data`). YouTube/TikTok sin comentario automático.
- Después de cada video: fila en `docs/registro-decisiones.md`, completar `publicacion.md`, `python3 scripts/publicacion.py indice`, commit/push, copiar el doc de métricas al Project (`claude/analisis-metricas-y-monetizacion.md`; `project_read` antes de `project_write`), enviar al usuario video + Word + portadas, y **`bash pipeline/respaldo.sh <pre>`**.
- Nunca poner claves o tokens en el repo ni en el chat. Atribución en commits: `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>` y `Claude-Session: …`.

## 7. Trampas conocidas
- Concat siempre 1,2,3,4,5,6,0. Un concat equivocado deja un archivo corrupto.
- Voz ≥1,15 de velocidad: acortar texto. No lanzar dos ejecuciones de voz a la vez.
- Revisar el Word generado: títulos/fuentes del video anterior se cuelan si se parte de uno viejo.
- WebFetch: space.com y phys.org no permitidos; los buscadores devuelven artículos viejos → verificar fechas de las noticias.
- Cambio de horario de Chile (abril): ajustar la conversión a UTC.
- PyPI y HuggingFace pueden no estar disponibles: el modelo de voz se baja de GitHub; no depender de `pip install` de paquetes nuevos.
