# DatoPixel: publicación automática (actualizado el 1/01/2027)

**Este documento reemplaza la versión del 17/11 (que describía un agendador propio con Google Cloud, ya descartado).** Las instrucciones vigentes para subir los videos están en la **sección 7 de `analisis-metricas-y-monetizacion.md`**. Resumen:

- **YouTube**: Zapier (`upload_video`, privado + `publish_at`), un video a la vez.
- **TikTok e Instagram**: Zernio (`posts_create` + `posts_update` para la hora exacta).
- **Primer comentario**: solo Instagram, con Windsor.ai (`create_comment`). YouTube y TikTok sin resolver.
- **Metricool**: ya no se usa para publicar (límite gratis de 20 posts al mes por red; se renueva el 1/12). Sus posts antiguos hay que borrarlos a mano.
- **Antes de programar**: subir la carpeta del video al repo `Bmoralesyez/datopixel` (rama `main`); las herramientas leen el video y la portada desde la URL raw de GitHub.
- **Registro técnico**: `docs/registro-decisiones.md` del repo. Agregar ahí cada cambio.
- **Respaldo** (no usar sin autorización del usuario, requiere Google Cloud): `scripts/youtube_scheduler.py` y `.github/workflows/youtube-scheduler.yml`.
- **Riesgo**: Zapier limita las subidas de YouTube en tandas (luego «throttled» durante horas); un video sin subir antes de su hora no sale en YouTube. Procedimiento y metadatos completos en `docs/directrices-vigentes.md` (sección Subida).
- **Temas y calendario**: las reglas vigentes (versión 2, 1/01/2027) están en `docs/directrices-vigentes.md`; no dejar días sin publicar.
