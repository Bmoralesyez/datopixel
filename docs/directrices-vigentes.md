# Directrices vigentes — versión 2, desde el 1/01/2027 (según el análisis del 29/12 ampliado el 1/01)

Reemplazan, donde choquen, las reglas de las secciones 4, 10 y 12 del documento de métricas y la versión del 8/12. Datos en `docs/analisis-mensual-2026-12.md`. **Análisis una vez por semana, los domingos** (primero: domingo 3/01/2027). Desde el 1/01 el usuario autorizó a actualizar estas directrices tras cada análisis sin preguntar, informándole los cambios, y a agregar un tercer video cuando el análisis lo justifique.

**Por qué**: en YouTube, que es la red que monetiza, el tema decide (de 138 a 536 vistas de promedio); en TikTok casi no (318 a 425) e Instagram es ruido. Deportes de récord o persona: 0 de 14 sobre 500 vistas. Historia, ingeniería y videojuegos: 0 de 12.

## Elección de tema (obligatorio, en este orden)
1. **Buscar antes de investigar**: `bash scripts/tema_existe.sh palabra1 palabra2 …` y leer la salida (`| grep -E "^==|carpeta|HAY"`; las coincidencias por subcadena son falsos positivos). Si hay coincidencia, no repetir el tema; solo «parte 2» explícita de videos con ≥500 vistas en YouTube.
2. **Deporte: al menos 1 por día y ≥1 de cada 2 videos, y solo de física de la técnica o del objeto** (efecto, aerodinámica, rebote, impacto, materiales, reglas que cambiaron un objeto; promedio 536 en YouTube y 10 de 19 sobre 500). **Récords o historia de una persona: máximo 1 por semana** y solo con un dato físico claro y un objeto (promedio 138).
3. **Actualidad: 2 por semana, en el cupo de las 16:00**, solo física, química o tecnología con un resultado concreto y noticias de menos de 10 días, con varias fuentes. Si no se encuentra una noticia de menos de 10 días confirmada por dos fuentes independientes (las listas de noticias, como ScienceDaily, repiten notas viejas: comprobar la fecha original en la fuente primaria), el cupo pasa a descubrimiento accidental o a deporte de física; no forzar actualidad (regla del 2/01/2027). La última actualidad fue el 24/12. Sin astronomía genérica ni partes 2 de videos con <500 vistas.
4. **Historia, ingeniería y videojuegos: máximo 1 por semana** (antes 2), cupo de las 18:00, solo con un objeto cotidiano o una paradoja y un protagonista. Sin historia sin protagonista.
5. **Prueba nueva (desde el 1/01): descubrimientos accidentales con objetos cotidianos** (teflón 1.064 vistas; siguiente: Velcro): 1 por semana. Se evalúa el 5/01 y el 19/01.
6. **Temas de temporada** (Navidad, Año Nuevo, fechas): solo si el tema cumple una regla anterior; por sí solos rinden poco (29 a 159 vistas).
7. **Gancho (primeros 3 s)**: persona u objeto concreto + contradicción.
8. Mantener: **3 videos diarios (14:00, 16:00 y 18:00) desde el 1/01 hasta el 17/01/2027** (decisión del usuario del 1/01; el tercero lleva, en este orden de prioridad: actualidad, descubrimiento accidental con objeto cotidiano, deporte de física, ciencia de un objeto); después el ritmo lo decide el análisis dominical; nunca dos videos a la misma hora; ≈65 s; «Mándaselo a…» con una afición o persona concreta; «activar notificaciones» solo en YouTube.

## Calendario sin huecos (nuevo)
- **No puede haber un día sin publicaciones** en ninguna red. El 26 al 29/12 hubo cuatro días vacíos y las vistas de YouTube bajaron de ≈620 a ≈90 por día. Antes de programar un video, revisar en `docs/estado-publicacion.md` que el siguiente cupo libre sea el primero sin cubrir, y cada domingo recorrer el calendario de 14 días hacia adelante.
- Mantener producción adelantada de al menos 7 días; si el calendario llega a fechas actuales, intercalar actualidad.

## Subida (sistema)
- **Orden**: primero subir a YouTube todo lo pendiente (el más cercano a su fecha primero) y después producir. Un video sin subir antes de su hora **no sale en YouTube**; si el 6/01 siguen pendientes los de la primera semana, el usuario los sube a mano en YouTube Studio. TikTok e Instagram leen el video por URL del repo (SHA del commit); no renombrar carpetas.
- **Zapier (YouTube)**: subidas en tandas de 1 a 5 y luego «throttled» durante horas. Una subida cada ≥1 a 2 min; al primer «throttled» pasar a producir y reintentar en cada ciclo. Enviar siempre los metadatos completos (título, descripción, tags, video, portada_A, privado + publish_at, categoría 27, idioma es, no para niños, sin notificar); los metadatos se leen del `guion_y_publicacion.docx` de cada carpeta. Las lecturas por la API funcionan.
- **Duplicados**: no crear un video sin correr `scripts/tema_existe.sh`. El usuario debe borrar en Studio N73u4Dh_674 (Bumerán) y rJvObA9hmC0 (Jabalina).
- Windsor.ai no tiene YouTube (solo Instagram). Primeros comentarios de Instagram pendientes desde el 14/12 (sin efecto medible: 0 respuestas; no invertir más tiempo que una pausa).
- Seguridad: nunca poner claves ni tokens en el repo ni en el chat.

## Control
- Calendario: `docs/estado-publicacion.md` y `docs/registro-decisiones.md`; cada video lleva su `publicacion.md`.
- Revisión semanal (domingo, junto con el análisis): (a) vistas por tipo en YouTube con la tabla del análisis, (b) cumplimiento de topes (récord ≤1, historia ≤1 por semana), (c) calendario sin huecos, (d) subidas pendientes de YouTube, (e) seguidores en las tres redes, (f) requisitos de monetización (cambian el 1/02/2027).
