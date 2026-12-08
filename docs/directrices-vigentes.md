# Directrices vigentes desde el 8/12/2026 (según la revisión del 8/12)

Reemplazan, donde choquen, las reglas de las secciones 4, 10 y 12 del documento de métricas. Próximo análisis: **a fin de mes (31/12/2026)**; hasta entonces no se cambian las reglas salvo error.

## Elección de tema (obligatorio, en este orden)
1. **Buscar antes de investigar**: `bash scripts/tema_existe.sh palabra1 palabra2 …` (carpetas, incluidas `SUBIDO - `, y registro). Si hay coincidencia, no repetir el tema; solo «parte 2» explícita de videos con ≥500 vistas en YouTube.
2. **Deporte: al menos 1 por día** (alternando 14:00 y 18:00) y ≥1 de cada 2 videos. **Preferir física de la técnica o del objeto** (efecto, estela, aerodinámica, rebote, impacto, materiales: Fosbury, pelotón, esquí en V, balones) sobre historias de récords de una persona (LZR 277, Beamon 215, Phelps 54 vs. 670 a 940 de los de técnica). Las historias de récords se limitan a 1 de cada 3 deportes y solo con un dato físico claro.
3. **Actualidad: 1 a 2 por semana, cupo extra a las 16:00**, solo física, química o tecnología con un resultado concreto (un experimento, una partícula, una medición) y noticias de menos de 10 días, con varias fuentes. Sin astronomía de actualidad genérica ni partes 2 de videos con <500 vistas. Resultado de la prueba: promedio 634 y mediana 525 (4 de 5 sobre 500).
4. **Historia, ingeniería y videojuegos**: máximo 2 por semana (antes 3), en el cupo de las 18:00 y solo con un objeto o persona concreta y una paradoja. Evitar historia sin protagonista (Gran Hedor 105, Concreto 98, Atari 22).
5. **Gancho (primeros 3 s)**: persona u objeto concreto + contradicción. Ejemplos que funcionaron: «Se rieron de él por saltar con esquís en V…», «el aire hace el trabajo difícil para el de adelante».
6. Mantener: 2 videos diarios (14:00 y 18:00) más el extra de actualidad a las 16:00; nunca dos videos a la misma hora; nada a las 10:00; ≈65 s (45 s a 1:30 si el tema lo pide); «Mándaselo a…» con una afición o persona concreta; «activar notificaciones» solo en YouTube.

## Subida (sistema)
- **Orden**: primero subir a YouTube todo lo pendiente (el más cercano a su fecha primero) y después producir videos nuevos. Si un cambio de video ya programado es necesario (p. ej. nueva locución), sube el nuevo, verifica y borra el viejo; TikTok e Instagram leen el video por URL del repo, así que basta empujar el archivo nuevo a `main` (no renombrar carpetas).
- **Zapier (YouTube)**: las lecturas por la API funcionan; las subidas funcionan en tandas de 1 a 3 y luego devuelven «throttled» durante varios minutos u horas. Procedimiento: una subida cada ≥2 min; al primer «throttled» pasar a otra tarea (producir un video) y reintentar 2 o 3 veces a lo largo del día; los borrados (`DELETE videos`) no se limitan. Usar URLs raw con el SHA del commit para evitar la caché de GitHub.
- **Duplicados**: no crear un video sin correr `scripts/tema_existe.sh`.
- Windsor.ai no tiene YouTube conectado (solo Instagram).
- Primeros comentarios de Instagram: poner los de los reels públicos que aún no lo tienen (desde el 27/11) cuando haya una pausa.

## Calendario y control
- El calendario de salida está en `docs/estado-publicacion.md` y en `docs/registro-decisiones.md`; cada video nuevo lleva su `publicacion.md`.
- Revisión de fin de mes (31/12): comparar (a) deportes de técnica y de récords, (b) actualidad, (c) historia/ingeniería con el tope de 2 por semana, (d) comentarios, (e) estado de Zapier, y revisar el avance hacia los requisitos de monetización (sección 2 del documento de métricas).
