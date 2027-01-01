# DatoPixel: publicación automática (actualizado el 1/01/2027)

**Este documento reemplaza la versión del 17/11 (que describía un agendador propio con Google Cloud, ya descartado).** Las instrucciones vigentes para subir los videos están en la **sección 7 de `analisis-metricas-y-monetizacion.md`**. Resumen:

- **YouTube**: Zapier (`upload_video`, privado + `publish_at`), un video a la vez. Para corregir un texto ya subido, un solo `PUT videos?part=snippet` que incluya `defaultAudioLanguage: es` (si se omite vuelve a en-US); no volver a subir el video.
- **TikTok e Instagram**: Zernio (`posts_create` + `posts_update` para la hora exacta).
- **Primer comentario**: solo Instagram, con Windsor.ai (`create_comment`). YouTube y TikTok sin resolver.
- **Metricool**: ya no se usa para publicar (límite gratis de 20 posts al mes por red). Sus posts antiguos hay que borrarlos a mano.
- **Antes de programar**: subir la carpeta del video al repo `Bmoralesyez/datopixel` (rama `main`); las herramientas leen el video y la portada desde la URL raw de GitHub (fijada al SHA del commit).
- **Registro técnico**: `docs/registro-decisiones.md` del repo. Agregar ahí cada cambio.
- **Respaldo del pipeline**: carpeta `pipeline/` del repo (motor de animación, voz, subtítulos, plantillas); `pipeline/respaldo.sh <prefijo>` después de cada video. Si el contenedor se reinicia, `pipeline/restaurar.sh` vuelve a bajar el modelo de voz.
- **Respaldo de subida** (no usar sin autorización del usuario, requiere Google Cloud): `scripts/youtube_scheduler.py` y `.github/workflows/youtube-scheduler.yml`.
- **Riesgo**: Zapier limita las subidas de YouTube en tandas (luego «throttled» durante horas); un video sin subir antes de su hora no sale en YouTube. Procedimiento y metadatos completos en `docs/directrices-vigentes.md` (sección Subida). Plan gratis: 100 tareas al mes; las llamadas MCP no gastan tareas hasta el 5/1/2027 y 1 cada una después (ver 7.7 del documento de métricas).
- **Temas y calendario**: las reglas vigentes (versión 2, 1/01/2027) están en `docs/directrices-vigentes.md`; no dejar días sin publicar.
