# Registro de decisiones: publicación automática

## 2026-11-16: Metricool gratis llegó a su límite
Metricool (plan gratuito) permite 20 posts publicados al mes, contados por red. Se alcanzó el 16/11 y fallaron en las tres redes los videos de Luna (10:00), barcos (14:00) y Foucault (18:00). El límite se renueva el 1/12. Se busca un método gratuito y mantenible.

## 2026-11-17: Viabilidad por red (solo análisis)
| Red | Veredicto | Motivo |
|---|---|---|
| YouTube | Viable | API oficial gratis; `videos.insert` con `privacyStatus=private` + `publishAt` agenda de verdad. |
| Instagram | Viable (cuenta propia, profesional) | Graph API: contenedor → `media_publish`. No agenda a futuro: se publica en el momento (requiere cron puntual). Token a renovar cada 60 días. |
| TikTok | No viable con app propia | Apps sin auditar solo publican en privado. Alternativas: Zernio (gratis, 2 cuentas) o publicar manualmente desde TikTok Studio. |

## 2026-11-17: Se implementa primero YouTube
- Script en Python, solo librería estándar (`scripts/youtube_scheduler.py`), sin dependencias que mantener.
- Agenda con `publishAt` al subir (privado hasta la hora): la hora de publicación no depende del cron de GitHub, que puede atrasarse 5-30 min.
- Metadatos leídos del `.docx` de cada video para no duplicar texto en una segunda fuente.
- Videos y portadas se leen del propio repo (sin hosting externo).
- Estado en `programacion/youtube.json`, guardado tras cada paso (incl. si el workflow falla) para no duplicar subidas.
- Primer comentario: se publica solo cuando el video ya es público.
- Secrets solo en GitHub Secrets. Refresh token: la app OAuth debe estar *In production* para que no caduque a los 7 días.

## Pendiente
- Prueba real con un video (no se pudo probar contra la API real desde este entorno; las pruebas usan respuestas simuladas).
- Verificar en la práctica que un proyecto no verificado puede agendar (desde 2/11/2026 ya no se fuerza a privado, pero hay que comprobarlo).
- Decidir método para Instagram y TikTok.
- Qué hacer con los posts ya agendados en Metricool desde el 17/11 (fallarán hasta el 1/12) y con los 3 del 16/11 que fallaron.

## 2026-11-19: Cambio de método para YouTube, sin Google Cloud
El usuario no quiere crear un proyecto en Google Cloud. Windsor.ai (conectores general y Social Media) no sube videos: en YouTube solo edita videos ya subidos y TikTok no tiene acciones de publicación. Instagram sí tiene `create_video_post` (publica al momento, desde una URL pública), pero no está conectado.

**Zapier (conector de Claude) sí sube a YouTube.** Acción `upload_video` + `upload_video_thumbnail`, con la app aprobada de Zapier; el usuario solo autorizó su canal con un clic.
- Prueba real (19/11): "¿Cómo flota un barco de acero?" subido como privado con `publish_at` 2026-11-20 14:00 (Santiago) = 17:00 UTC. Zapier lo aceptó (a pesar de su nota "solo Partner"), YouTube devolvió `privacyStatus=private` y `publishAt` correctos, y la portada quedó aplicada. Video leído desde la URL raw de GitHub.
- Zapier no tiene acción de comentar, así que el primer comentario queda pendiente (posible vía `_zap_raw_request` a `commentThreads`).
- El script de `scripts/youtube_scheduler.py` y su workflow quedan como respaldo; no hace falta configurar los Secrets si se usa Zapier.

## 2026-11-19: Instagram vía Windsor.ai for Social Media (prueba real)
- Conectada la cuenta datopixel3d (Instagram Login). Acción `create_video_post` publica un Reel desde una URL pública (raw de GitHub); `create_comment` agrega el primer comentario.
- Prueba: Reel "Barco de acero flota" publicado a las 22:00 (Santiago) con texto del .docx, aparece en el feed; primer comentario publicado. Media id 18109477697629549.
- Limitación: publica al momento, sin programación. Portada personalizada solo JPEG por URL; se usó el primer fotograma.
- TikTok: ninguna herramienta conectada publica (Zapier solo tiene anuncios/leads, Windsor solo lee). Opciones: Metricool solo para TikTok desde el 1/12 (20 al mes por red), o manual.

## 2026-11-20: TikTok vía Zernio (prueba real)
- Zernio (conector MCP, OAuth) con la cuenta TikTok @datopixel3d conectada; plan gratis (2 primeras cuentas, posts ilimitados, programación). Cuenta sana y con permiso `video.publish`.
- Prueba: "Barco de acero flota" publicado en TikTok con `posts_publish_now` desde la URL raw de GitHub (estado "published"). Post ID Zernio 6b00d13212205d28e28e9f78.
- Pendiente: confirmar en la app que quedó público con buena calidad, probar programación (`schedule_minutes`) y encontrar cómo agregar el primer comentario (la herramienta de Zernio solo responde comentarios existentes).
- Estado por red: YouTube = Zapier (programa hora); Instagram = Windsor (al momento); TikTok = Zernio (programable según documentación, por verificar).

## 2026-11-20 — Prueba en 3 redes: Péndulo de Foucault (programado)
- Video: `DatoPixel/Pendulo de Foucault - 13-11-2026`. Publicación programada para sáb 21/11 14:00 Santiago (17:00Z) en las 3 redes.
- YouTube (Zapier `upload_video`, privado + `publish_at`): id `oUcl_Y2LE_w`, confirmado `privacyStatus=private`, `publishAt=2026-11-21T17:00:00Z`.
- TikTok (Zernio, cuenta datopixel3d): post `6b00d20dfda4cd21d00e4c84`, estado `scheduled` 17:00Z.
- Instagram (Zernio, cuenta datopixel3d): post `6b00d20e9956cdf1a3d3e3c7`, estado `scheduled` 17:00Z.
- Nota: `posts_create` solo acepta minutos relativos y quedó a 16:59Z; se corrigió con `posts_update(scheduled_for)`.
- Pendiente: verificar que las 3 salgan a la hora; primer comentario en YouTube/TikTok/Instagram (Zernio no puede crear comentario propio).

## 2026-11-21 — Videos pendientes (Metricool no los publicó): programados en las 3 redes
Se cruzó la lista de Metricool con el canal de YouTube: 12 videos no estaban publicados. Se programan 2 al día (14:00 y 18:00 Santiago) desde el 21/11. "Luna cara oculta" se excluye: mismo título/tema que el video "Luna" ya publicado (10/11), pendiente de decisión del usuario.

| Video | Hora (Santiago) | YouTube (Zapier) | TikTok (Zernio) | Instagram (Zernio) |
|---|---|---|---|---|
| Space Invaders | 21/11 18:00 | nS5s4VbZGrA | 6b00d32a420d378124ff0852 | 6b00d32bea46b2536f2f1d0b |
| Golf hoyuelos | 22/11 14:00 | rKJeDtHDec8 | 6b00d32e77e9ba45a67c249a | 6b00d32f420d378124ff0868 |
| GPS y relatividad | 22/11 18:00 | cCW8DTeh5AY | 6b00d33077e9ba45a67c24ab | 6b00d33277e9ba45a67c24b3 |
| Balón sin giro | 23/11 14:00 | oKis1tuSziA | 6b00d334420d378124ff0883 | 6b00d33594b71f24ba805c1d |
| Bumerán | 23/11 18:00 | s7gbom5CEec | 6b00d33cea46b2536f2f1d3c | 6b00d33eea46b2536f2f1d51 |
| Estrella fugaz | 24/11 14:00 | qDYsk2Zecd0 | 6b00d34077e9ba45a67c250b | 6b00d341ea46b2536f2f1d59 |
| Moneda girando | 24/11 18:00 | onvF8Iu8Xiw | 6b00d34377e9ba45a67c2522 | 6b00d34494b71f24ba805c82 |
| Pelota de tenis | 25/11 14:00 | hdxfjyyDkc0 | 6b00d34a94b71f24ba805cb8 | 6b00d34cea46b2536f2f1d95 |
| Básquetbol efecto | 25/11 18:00 | gUXANrbuKxY | 6b00d34eea46b2536f2f1da6 | 6b00d34f77e9ba45a67c2534 |
| Anillos de Saturno | 26/11 14:00 | pZVqK5Y-8P4 | 6b00d35130d622eb4762c08b | 6b00d353ea46b2536f2f1dc3 |
| Luna se aleja | 26/11 18:00 | M8AT94MsZSY | 6b00d354ea46b2536f2f1dd2 | 6b00d35630d622eb4762c09c |

- Zapier limita las subidas a YouTube en paralelo ("throttled"): hay que subir de a una, con pausa. Tras 8 subidas seguidas volvió a devolver throttled de forma sostenida; quedan 3 por subir.
- Los posts de Zernio quedan a la hora exacta con `posts_update(scheduled_for)` tras crearlos con `schedule_minutes`.
- Los posts de Metricool de esas fechas seguirán en su cola y fallarán: conviene borrarlos desde Metricool antes del 1/12 para que no se dupliquen al renovarse el límite.

## 2026-11-21 — Análisis de horarios y frecuencia; documentos actualizados
- Se actualizó `docs/analisis-metricas-y-monetizacion.md` (nueva sección 6 con el resultado de la prueba de horarios y de 3 videos diarios, y sección 7 con las instrucciones del sistema de subida actual) y `docs/publicacion-automatica.md`. Ambas copias se subieron también al proyecto de Claude.
- Resultado: la hora casi no cambia las vistas (10:00 ≈ 14:00 en YouTube); 3 videos al día no restan vistas a cada video (2 días de prueba); 45 s retiene más en proporción pero no da más vistas. Con Metricool gratis, 3 videos al día no son factibles (9 posts al día frente a 20 al mes por red); con Zernio y Zapier sí.
- Anomalía: el video de las ruedas del tren (12/11) tiene 2 vistas en YouTube estando público.
- Metricool no permite borrar posts desde el conector: borrarlos a mano en el planificador.
- Zapier: los 3 videos de YouTube pendientes (básquetbol, Saturno, Luna se aleja) siguen bloqueados por límite de velocidad.

## 2026-11-21 — Decisiones del usuario: frecuencia, duración y temas
- **2 videos diarios (14:00 y 18:00)** para no saturar los servicios; el tercer video de las 10:00 queda suspendido.
- **Duración estándar ≈65 s**, con holgura de 45 s a 1:30 según el tema.
- **Temas**: análisis de apoyo por video (vistas, me gusta por 1.000 vistas, compartidos, suscriptores) en `docs/analisis-metricas-y-monetizacion.md`, sección 6.6. Lo más fuerte: física del deporte y vehículos (F1, Roberto Carlos; el básquetbol es un caso aparte). Historia y videojuegos con historia (Tetris, Eiffel) convierten suscriptores. Lo más débil: fenómenos físicos genéricos y temas muy técnicos sin protagonista. 
- Prueba natural: 4 de los 11 videos programados del 21 al 26/11 son de deporte; comparar el 28/11 contra el resto antes de subir la frecuencia de ese estilo.

## 2026-11-21 — Registro de publicación por video y marca "SUBIDO"
- Cada carpeta de video tiene `publicacion.md` (estado por red, hora, herramienta, ID, primer comentario). Script `scripts/publicacion.py`: `indice` genera `docs/estado-publicacion.md`; `marcar --aplicar` agrega el prefijo "SUBIDO - " a las carpetas publicadas en las 3 redes.
- Se marcaron 19 carpetas (publicadas en las 3), 11 quedan programadas y `Luna cara oculta` sin subir (excluida).
- No se renombra antes de publicar: los posts programados (Zernio, Zapier) leen el video por URL raw de GitHub y se romperían.
- Las URLs raw de las carpetas renombradas cambian a `.../DatoPixel/SUBIDO%20-%20<tema>.../video.mp4`.
- Péndulo de Foucault salió a las 14:00 en las 3 redes: confirmado (YouTube público con 108 vistas, TikTok e Instagram `published`). Sigue pendiente su primer comentario en Instagram.
- Zapier sigue devolviendo "throttled" para subir los 3 videos de YouTube pendientes (básquetbol, Saturno, Luna se aleja) incluso 14 horas después; la hipótesis del cupo diario no se confirmó.

## 2026-11-21 — Primer comentario de Instagram del péndulo de Foucault
- Se obtuvo el `media_id` (18189638011369937) con Windsor `get_data` (conector `instagram`, campos `media_id`, `media_caption`, `media_permalink`, `timestamp`) y se publicó con `create_comment` el texto "¿Qué otra prueba te gustaría ver? 👇" (comentario 18140526271632509).
- `publicacion.md` del video actualizado. El flujo queda documentado en la sección 7.4 de `docs/analisis-metricas-y-monetizacion.md`.

| Salto Fosbury | 27/11 14:00 | QR_6aUSfzK0 | 6b0257a74a5e4a06b9f0693a | 6b0257a8108af21c273c0866 |
| Eclipse 1919 Einstein | 27/11 18:00 | VzzHBFC_1OY | 6b02652b4a306be548224c91 | 6b02652ca53c54e9edd243b7 |

## 2026-11-22 — Subida de los 3 últimos videos a YouTube
Básquetbol (gUXANrbuKxY), Anillos de Saturno (pZVqK5Y-8P4) y Luna se aleja (M8AT94MsZSY) quedaron programados con Zapier, subiendo de a uno (funcionó sin bloqueo). Con esto, los 13 videos programados (11 + Fosbury + Eclipse 1919) están en las 3 redes. Primera franja libre: 28/11 14:00.
| Frenada F1 | 28/11 14:00 | XftOs6f8jTY (subido 22/11 tras throttled) | 6b03750e38ddb111c21fc3b9 | 6b03750f38ddb111c21fc3c2 |
| Apolo 13 filtro CO2 | 28/11 18:00 | pzX4ZTOqL48 | 6b037c025bf2792c87aa7e23 | 6b037c048227da371868f4a8 |
| Eratóstenes midió la Tierra | 29/11 14:00 | QvRDexnuPA0 | 6b04f818f187cbf25e9bb882 | 6b04f819f187cbf25e9bb88f |
| Salto de esquí V | 29/11 18:00 | Q4HeBwzHZ2E | 6b04fd777a183da92f578ef7 | 6b04fd7879983984b59de4f8 |

## 2026-11-24 — Luna cara oculta descartada y primeros comentarios de Instagram
- El usuario decidió que "Luna cara oculta - 15-11-2026" no se publica (mismo tema que la Luna del 10/11). La carpeta queda sin subir.
- Primeros comentarios publicados con Windsor `create_comment` en los Reels ya públicos: Space Invaders (17901807567394672), Golf (17961501885017511), GPS (18081149900481110), Balón sin giro (17980195734176691), Bumerán (17969080967982426). Los de los demás Reels se publican cuando cada uno salga.
| Atari cartuchos enterrados | 30/11 14:00 | gjaagec1tFk | 6b05b4afe73f9b60c4a20d3f | 6b05b4b25601072366bf05ff |
| Pale Blue Dot Voyager | 30/11 18:00 | xc4tr_-VvvM | 6b0646730f4bfc71d6c2ec78 | 6b0646740f4bfc71d6c2ec82 |
| Semmelweis lavado de manos | 01/12 14:00 | DIa4lYX7gFk | 6b064b0918dbb4068e6dbdc9 | 6b064b0a26ee4661c7fe6f6e |
- 24/11 23:30–23:50: Zapier/YouTube respondió 429 (demasiadas solicitudes) en 4 intentos espaciados; quedan SIN subir a YouTube: Pale Blue Dot (30/11 18:00) y Semmelweis (01/12 14:00). TikTok e Instagram de ambos ya están programados. Reintentar YouTube (uno a la vez) con los títulos/descripciones de cada publicacion.md.
- Comentarios IG publicados 24/11: Moneda (18143640814646177), Estrella fugaz (18105296801643338).
| Microondas parte 2 uvas plasma | 01/12 18:00 | AHVFPazWEZc | 6b06567176a195fc16397b6c | 6b065672d24e6d7fe034da1b |
- 25/11 00:30–01:20: Zapier/YouTube sigue limitado (429 / throttled). Pendientes en YouTube: Pale Blue Dot (30/11 18:00), Semmelweis (01/12 14:00), Microondas parte 2 (01/12 18:00). Posible causa: límite diario de subidas de YouTube (se renueva ~05:00 hora de Santiago). Reintentar uno a uno.
- 25/11: primeros comentarios de Instagram añadidos (Windsor `create_comment`) a Reels que no tenían: Patinador (18146260468729082), Gatos (18134922952874172), Microondas (18128206046029333), Luna/«no cambia de tamaño» (17878665045695043). Anteriores del 24/11: Moneda (18143640814646177), Estrella fugaz (18105296801643338). Reels de 9–14/11 siguen sin comentario (publicados por Metricool antes del sistema; no se han comentado).
| Peloton ciclista estela | 02/12 14:00 | s6oPzy3e8Zw | 6b06bdf438460d88a719257b | 6b06bdf5109b98542f4d9e27 |
| Paradoja de Olbers | 02/12 18:00 | vXYE122Czig | 6b078a29f03d7dff5f1e0257 | 6b078a2b79f0f80e0b1a4f66 |
- 25/11 07:45: YouTube sigue 'throttled' pasadas las 05:00 (Santiago), así que no era solo la cuota diaria. Pendientes en YouTube: Pale Blue Dot, Semmelweis, Microondas parte 2, Pelotón ciclista. Por indicación del usuario se sigue produciendo para TikTok/IG y se pondrá YouTube al día cuando se pueda.
| Gran Hedor de Londres | 03/12 14:00 | dEzMKZTarfE | 6b08941b2e5d4c4775cd1ff2 | 6b08941cb9f666985749e5bb |
- 26/11 17:20: Zapier/YouTube volvió a funcionar. Subidos Gran Hedor, Olbers y Pale Blue Dot (3 seguidos en ~1 min); el 4.º (Semmelweis) y un reintento a los ~2 min dieron 'throttled without retry'. Parece un límite por ráfaga/ventana: subir de a 1–2 por tanda y esperar. Siguen pendientes en YouTube: Semmelweis (01/12 14:00), Microondas parte 2 (01/12 18:00), Pelotón (02/12 14:00).
- 26/11 22:25: YouTube al día. Semmelweis DIa4lYX7gFk, Microondas parte 2 AHVFPazWEZc y Pelotón s6oPzy3e8Zw subidos con ~2 min entre cada uno (sin 429). Regla práctica: espaciar subidas ≥2 min.
| Moai que caminaron | 03/12 18:00 | g2SjtRRV1XU | 6b08de3586579aedae316660 | 6b08de37de90dbd69432a5f7 |
- 26/11 22:35: IG primer comentario publicado en Saturno y Luna se aleja. Próximo hueco libre: 4/12 14:00.
| Velero contra el viento | 04/12 14:00 | 3bhoHXNOHnA | 6b08e01032939cf734494695 | 6b08e01232939cf73449469f |
- 26/11 22:50: sin errores 429 con subidas espaciadas ~7 min. Próximo hueco libre: 4/12 18:00.
| Pong primera máquina monedas | 04/12 18:00 | lmBgvrNGHAk | 6b09b9fa30781d15b7f32e7e | 6b09b9fb866509866a59774c |
- 27/11 14:20: Zapier/YouTube volvió a 'throttled without retry' (2 intentos con 1 min de diferencia) tras 8 subidas exitosas el 26/11. Posible límite diario/ventana. Pong pendiente en YouTube (publish_at 2026-12-04T18:00:00-03:00).
- 28/11 00:33: Pong subido a YouTube (lmBgvrNGHAk) al primer intento tras ~10 h de espera. Patrón: tras una racha de subidas Zapier bloquea unas horas; reintentar después.
| Voyager 1 un día luz (actualidad, parte 2 de Pale Blue Dot; 3.er video extra) | 01/12 16:00 | sZ4mmgUyYpg | 6b0bb39d69ddff53623a29dd | 6b0bb3a069ddff53623a29ef |
- 29/11 02:20: **Decisión de horario según el análisis del 28/11.** (1) Los videos más fuertes (actualidad, deporte y partes 2) van en la franja de las 14:00 (en YouTube rinde ≈570 vs ≈344 de las 18:00, aunque con confusión de tema); las 18:00 llevan los temas de historia, ingeniería y videojuegos. (2) Los videos de actualidad saltan la cola: se mueven a la primera franja de las 14:00 posible. Ver sección 10 del documento de métricas. Se movió Semmelweis (history) del 1/12 14:00 al 5/12 14:00 en las 3 redes para dejar el hueco al video de Voyager 1 (parte 2 de Pale Blue Dot, que sale el 30/11 18:00).
- 29/11 02:20: **Nuevo método para reprogramar YouTube**: Zapier `youtube_make_api_mutating_request` (PUT a `https://www.googleapis.com/youtube/v3/videos`, `part=status`, cuerpo `{"id":..,"status":{"privacyStatus":"private","publishAt":"ISO","selfDeclaredMadeForKids":false,"embeddable":true,"publicStatsViewable":true,"license":"youtube"}}`). Probado con Semmelweis: devolvió 200 y `publishAt` correcto. Zernio: `posts_update` con `scheduled_for`.
- 29/11 02:30: **Corrección por indicación del usuario: no se reemplazan videos ya programados.** Los videos de actualidad se agregan como **tercer video extra** en una hora libre del mismo día (p. ej. 16:00) hasta que haya hueco libre en el calendario normal. Semmelweis volvió a 01/12 14:00 (YouTube, TikTok e IG) y Voyager 1 quedó el 01/12 a las 16:00 (YouTube sZ4mmgUyYpg y Zernio, verificados). Esto reemplaza la nota anterior de mover Semmelweis; el hito de «saltar la cola» queda anulado.
| Mensaje por gravedad a través de un muro (actualidad, 3.er video extra) | 02/12 16:00 | Td8P7K1AtCQ | 6b0bc7c895542ef6ca993a4a | 6b0bc7cb95542ef6ca993a5b |
- 29/11 03:45: segundo video de la prueba de actualidad (estudio de la Universidad de Queensland, 18-19/11/2026). Programado como tercer video extra el 2/12 a las 16:00 (sin reemplazar nada). Masa del contrapeso: EurekAlert 1,8 t y Gizmodo 1,9 t; el video dice «casi dos toneladas».
| Positrón de antimateria atrapado meses (actualidad, 3.er video extra) | 03/12 16:00 | CD9AneoFs8E | 6b0c69949992cde904c7e30a | 6b0c69989992cde904c7e31c |
- 29/11 15:10: tercer video de la prueba de actualidad (Northwestern, Physical Review Letters; ScienceAlert 22/10, Sun-Times 30/10, ScienceDaily 25/11). Es noticia de hace unas semanas: la próxima vez priorizar noticias de menos de 10 días. **Corrección**: el Word del video de gravedad había quedado con el párrafo de «Fuentes» de Voyager; se regeneró con EurekAlert, Gizmodo y APS News y se actualizó en el repo.
| Agujero negro primordial dentro de estrellas (actualidad, 3.er video extra) | 04/12 16:00 | 0veU5dfqqRM | 6b0c6d75d0d12a5885b57d84 | 6b0c6d7962a2470656044931 |
- 29/11 15:30: cuarto video de la prueba de actualidad (MIT, The Astrophysical Journal, 19/11/2026; es una hipótesis, no un hallazgo; el video lo presenta como propuesta). Fuentes: MIT News y Live Science (otro estudio, Max Planck, sobre «estrellas de Hawking»).
- 29/11 15:45: primeros comentarios de Instagram puestos (Windsor `create_comment`): Fosbury (media 17956257864303496), Eclipse 1919 (18168461713489650), Frenada F1 (18102498020655328), Apolo 13 (18019830251990847) y Eratóstenes (18579742756075876). Pendientes cuando sean públicos: los reels de 29/11 18:00 en adelante, incluido Esquí V y los de actualidad (Voyager 1/12 16:00, gravedad 2/12 16:00, positrón 3/12 16:00, agujero negro 4/12 16:00).

| Traje LZR Racer rompio 23 records (natación, cupo normal) | 05/12 14:00 | IMKEgKrdewo | 6b0cce088e0db05192b12939 | 6b0cce098e0db05192b1293d |
- 29/11 22:15: primer video en el cupo normal libre (5/12 14:00). Datos de Wikipedia y Scientific American; el 24 % de reducción de arrastre es cifra de Speedo (el video dice «según la marca»); no se consultó el reglamento original de la FINA (queda dicho en el Word).
| Relatividad cambia triple enlace y color del oro (actualidad, 5.º video extra) | 05/12 16:00 | aP63UL4b0Ws | 6b0cfed9f2751d31ef3ea1d7 | 6b0cfedaf2751d31ef3ea1db |
- 30/11 02:00: quinto video de la prueba de actualidad (Universidad Brown, Science, nota ScienceDaily 21/11/2026). Gancho: relatividad y color del oro/mercurio/batería (Wikipedia). No se leyó el artículo original de Science (de pago); queda dicho en el Word. Con este ya son 5 actualidad (1/12–5/12 a las 16:00); evaluar el 8/12.
| Martillo y pluma en la Luna Apolo 15 (cupo normal, historia) | 05/12 18:00 | -plsVkNOl-I | 6b0ddebd297d19844e7784ef | 6b0ddebd297d19844e7784f3 |
- 30/11 20:40: el entorno de trabajo se perdió (motor 3D, voz, scripts). Se reconstruyó todo en `pipeline/` (motor numpy, voz Kokoro con conversor propio de fonemas, audio, ensamblado, plantillas de Word y portada) y se respaldó en el repo; ver `pipeline/README.md`. Apolo 15 es el primer video con el motor nuevo (estilo equivalente, no idéntico; voz con otro conversor de fonemas). Datos de NASA NSSDC y Britannica; la gravedad lunar de 1/6 es dato general sin fuente de la sesión; el NSSDC no da la fecha en el texto.
| Bob Beamon salto largo Mexico 1968 (cupo normal, deporte/historia) | 06/12 14:00 | ktOLmg0nxP0 | 6b10d13fe742a245b01b59bc | 6b10d14058fbf215c5b8b69d |
| Concreto romano que se cura solo, Panteón (cupo normal, historia/ingeniería) | 06/12 18:00 | IT6YD7XHw_k | 6b10d3189f5beec84839caf8 | 6b10d319c1b5ea70706fe688 |
| Apolo 13 parte 2, corrección de rumbo con el terminador (parte 2, cupo 18:00) | 08/12 18:00 (movido el 4/12 desde 7/12 14:00) | IVdeyy8n9RI | 6b11765c9a8c4a38010f648d | 6b11765d1f286089dc5d5cb0 |
| Torre de Pisa, cómo se salvó (cupo normal 18:00, ingeniería/historia) | 07/12 18:00 | lfotw0OgN84 | 6b12354e2c27676fe840f275 | 6b12354f2c27676fe840f27d |
| Phelps gana por una centésima, Pekín 2008 (deporte, cupo normal 14:00) | 07/12 14:00 | QSNmOHCXwTI | 6b1243dab3deb9fd0e3b2334 | 6b1243da615e1a159dd1a008 |
| Javelina Uwe Hohn 104 m y cambio de 1986 (deporte, 14:00) | 08/12 14:00 | Yr0nTYopAoo | 6b1311aa5b1d044fc60c2f23 | 6b1315321f1a78ca5c668eb7 |
| Curling: por qué se curva la piedra y por qué se barre (deporte/física, 14:00) | 09/12 14:00 | dmxqdVzF3gE | 6b132248b454850d8e09820c | 6b13224f9271a35e27a98ce9 |
| Marie Curie: cuadernos radiactivos (física/historia, 18:00) | 09/12 18:00 | 3Mpd961K2LY | 6b13284d3d8509969e0e396d | 6b13284e8a172d0fdd88cf35 |
| Kipchoge: maratón bajo dos horas que no es récord (deporte, 14:00) | 10/12 14:00 | z8wzL6TdQRs | 6b1367fada62f85408ef09b2 | 6b1367fbfd3ac6a1eb510125 |
| Duplantis: 15 récords de garrocha y la física del salto (deporte, 18:00) | 10/12 18:00 | YLKA-2qYOok | 6b136a121e6136b0b4ad323f | 6b136a121d3a254b866525c9 |
| Salida en falso: Devon Allen y Bolt, límite de 0,1 s (deporte, 14:00) | 11/12 14:00 | oVgNgdm1ShE | 6b1377d85a88f995e5b86392 | 6b1377d9400bbfa70ddd4420 |
| Quan Hongchan: oro a los 14 y entrada sin salpicadura (deporte/física, 18:00) | 11/12 18:00 | CxzkjE3IStY | 6b1379a5c86550443e564114 | 6b1379a63a6bfd8811006c27 |
- 02/12 23:40: segundo video con el motor reconstruido. Datos de World Athletics (nota del 50.º aniversario) y CS Monitor; la fecha exacta 18/10/1968 se deduce de la nota; el viento «justo el máximo permitido» es dato débil (CS Monitor lo cuestiona; queda dicho en el Word). Tema elegido para el público mexicano (25,6 % de las vistas en YouTube).
- 02/12 23:55: tercer video con el motor reconstruido. Fuente única: MIT News (6/1/2023) sobre el estudio de Science Advances (Masic et al.); no se leyó el artículo original. El Panteón (128 d. C., cúpula de concreto sin armadura más grande) viene de la misma nota, sin dimensiones (el video no las cita). El experimento de autorreparación es de laboratorio, no del Panteón; el video no afirma lo contrario. Primer cupo libre siguiente: 7/12 14:00.
- 03/12 11:50: Apolo 13 parte 2 (parte 2 de la semana del 7/12, en el cupo fuerte de las 14:00). Fuente principal: NASA/NTRS, Goodman (AIAA 2009-6455), MCC-5 a las 105:18 GET, 14 s, DPS al 12,6 %, 7,8 pies/s; roles de la tripulación de Universe Today (secundaria). No se pudo leer la transcripción original (Apollo Flight Journal). La causa de la trayectoria plana no está determinada y el video no la afirma. Se corrigió un typo de la descripción de YouTube con PUT snippet (cuidado: incluir defaultAudioLanguage al editar, si no vuelve a en-US). Primer cupo libre siguiente: 7/12 18:00.
- 04/12 00:50: Torre de Pisa (ingeniería). Fuentes: Ingenia (contrapesos 600 t en 1993 y 900 t en 1995, extracción bajo el lado norte, 0,5° / 44 cm en el séptimo piso a sept. 2001) y NOVA/PBS (sin masas). No se verificó la inclinación actual ni la reapertura al público; el video no las afirma. Primer cupo libre siguiente: 8/12 14:00 (ojo: evaluar actualidad el 8/12).
- 04/12 02:10: revisión de métricas (sección 12 del documento de métricas): el deporte domina en YouTube (7 de 8 sobre 660 vistas); la hora no explica las diferencias. Nuevo calendario con deporte diario. Apolo 13 parte 2 se movió al 8/12 18:00 (PUT status.publishAt en YouTube y posts_update en Zernio) porque es parte 2 de un original flojo (47 vistas). **Cuidado al reprogramar en YouTube: el PUT de `status` reinicia `embeddable` y `publicStatsViewable` a false si no se incluyen; enviar siempre `privacyStatus`, `publishAt`, `selfDeclaredMadeForKids:false`, `embeddable:true`, `publicStatsViewable:true`, `license:youtube`.** Se revisaron los 8 videos aún programados el 4/12 y todos tienen ambos campos en true. Phelps ocupa el 7/12 14:00 (fuentes: SwimSwam e Illumin; no se verificaron tiempos finales ni Omega). La llamada de Zapier funcionó el 4/12 después del fin nominal de la prueba. Primer cupo libre: 8/12 14:00.
- 04/12 16:40: Javelina (Uwe Hohn 104,80 m en 1984 y cambio de diseño de 1986), deporte para el cupo del 08/12 14:00. Fuente única: World Athletics (historia de las especificaciones del implemento); el contraste con SI Vault no se pudo hacer por el límite de uso. Lugar y fecha exacta del lanzamiento no verificados (el video dice solo 1984); causa del cambio (caídas planas) según una sola fuente; «entre seis y ocho por ciento» redondea 5,9 % y 8,1 %. Programado: YouTube Yr0nTYopAoo, TikTok 6b1311aa5b1d044fc60c2f23, Instagram 6b1315321f1a78ca5c668eb7. Primer cupo libre siguiente: 9/12 (mantener deporte diario).
- 04/12 17:30: Curling (física del deporte), cupo 09/12 14:00. Fuentes: UNSW (2022) y McGill OSS; no se leyeron los artículos originales (Uppsala, estudio japonés 2020). La curva se presenta como problema abierto; «la fricción asimétrica predice la dirección contraria» según el resumen de UNSW. No hay cifra de cuánto más lejos llega la piedra barrida; el video no la da. Primer cupo libre siguiente: 9/12 18:00 (deporte o historia con gancho concreto).
- 04/12 22:30: Marie Curie (gancho concreto: objeto + permiso), cupo 09/12 18:00. Fuentes: CS Monitor 2011 y Gizmodo (se repiten entre sí; no se consultó la BnF). Verificación media-débil; no se afirma que el radio-226 sea el contaminante. Con esto, historia/ciencia lleva 1 en la semana del 7/12 además de Pisa y Apolo 13 p2 (cuidar el máximo de 3). Primer cupo libre siguiente: 10/12 14:00 (debe ser deporte).
- 04/12 23:00: Kipchoge Ineos 1:59 (deporte), cupo 10/12 14:00. Fuentes: World Athletics (datos de Viena) y CU Boulder (estudio de rebufo: extrapolación de un experimento con 12 corredores en cinta; 3:42–5:29 para el tamaño y velocidad de Kipchoge). Es distinto del video del pelotón ciclista (aquel trata la estela en bici). La rotación de liebres no está descrita en la fuente de World Athletics. Primer cupo libre siguiente: 10/12 18:00; el 11/12 14:00 debe ser deporte si no hay otro ese día.
- 04/12 23:50: Duplantis (deporte), cupo 10/12 18:00. Fuentes: Sky Sports (récord 6,31 m el 12/03/2026, 15.º; anterior 6,30 m en Tokio; Lavillenie 6,16 m de 2014) y Popular Science 2009 (física: ~10 m/s, ≈5,1 m solo con energía cinética). Verificación media; la física es una sola nota de 2009; si Duplantis bate otro récord antes del 10/12, «la última vez» queda desactualizado. Se eligió deporte para respetar el tope de 3 videos de historia/ciencia/ingeniería de la semana del 7/12 (Pisa, Apolo 13 p2, Curie). Primer cupo libre siguiente: 11/12 14:00 (deporte); evaluar el 8/12 la prueba de actualidad.
- 05/12 00:00: Salida en falso (deporte), cupo 11/12 14:00. Fuentes: World Athletics (Bolt, Daegu 2011) y un preprint de arXiv (Allen 2022, origen del umbral, 1 de cada 362, 26 ms); el preprint no está revisado por pares y tiene inconsistencias internas (las cifras usadas son las de la Tabla 3 / intro). Verificación media. Primer cupo libre siguiente: 11/12 18:00; 12/12 14:00 debe ser deporte si no hay otro ese día. Semana del 7/12: historia/ciencia/ingeniería = 3 (Pisa, Apolo 13 p2, Curie) y deporte = 6.
- 04/12 23:55: Quan Hongchan (deporte), cupo 11/12 18:00. Fuentes: CBC (14 años, 466,20 pts, 7 jueces con 10 en 2.º y 4.º salto y seis dieces más en el último) y Science News (Gregorio, GWU, APS-DFD 2022: cavidad de aire evita la salpicadura). Verificación media; el video no atribuye los dieces de Quan a la entrada rasgada. La fecha exacta de la final no está en la fuente. Primer cupo libre siguiente: 12/12 14:00 (deporte si no hay otro ese día). Pendiente 8/12: evaluar la prueba de actualidad.

| Nadia Comăneci: primer 10 perfecto y marcador 1.00 (deporte/historia, 14:00) | 12/12 14:00 | DxFSGpOnNJs | 6b1442a407480fa15ac5f14a | 6b1442a507480fa15ac5f153 |
- 05/12 05:05: Nadia Comăneci (gancho concreto: marcador que mostró 1.00), cupo 12/12 14:00. Fuentes: Olympics.com (dos notas) y Britannica. Verificación media-buena; las fuentes difieren en cómo se repartieron los siete dieces (el video solo dice «siete en total»); la pregunta de la empresa de marcadores (Omega) viene de una sola fuente; no se verificó el número de jueces (la animación muestra cinco, ilustrativo). Voz em_santa confirmada por el usuario (se descartaron Alex, Dora y Piper por ahora). Primer cupo libre siguiente: 12/12 18:00 (historia/ciencia con gancho concreto o deporte; 12/12 ya tiene deporte).
| Mundial 1930: final y leyenda de los dos balones (deporte/historia, 18:00) | 12/12 18:00 | 77TB9mQN-tQ | 6b1444954054e9abc82991f4 | 6b144496b25293c2617a8511 |
- 05/12 15:10: final del Mundial 1930 (leyenda de los dos balones), cupo 12/12 18:00 (esa semana ya está al tope de historia/ciencia, por eso deporte). Fuentes: FIFA, When Saturday Comes y Google Arts & Culture. Verificación media: FIFA dice un balón distinto por tiempo; WSC dice que no hay fuente de la época y que fotos muestran el Tiento todo el partido; el video lo presenta como leyenda sin respaldo. **YouTube NO programado: Zapier devolvió «throttled without retry» en 3 intentos (14:55–15:10).** TikTok e Instagram sí quedaron programados. Pendiente: subir a YouTube con los mismos parámetros (carpeta del repo, publishAt 2026-12-12T18:00:00-03:00) cuando Zapier lo permita; revisar plan de Zapier. Primer cupo libre siguiente: 13/12 14:00 (deporte).
| Abebe Bikila: maratón descalzo, Roma 1960 (deporte/historia, 14:00) | 13/12 14:00 | S1gOtRSDkX4 | 6b14474a1bdb88294f11e684 | 6b14474cb55c0fc9fdfe6090 |
- 05/12 16:00: Bikila (gancho: ganó descalzo y batió el récord), cupo 13/12 14:00. Fuentes: World Athletics y Olympics.com. Verificación buena en lo central; el motivo de ir descalzo difiere entre fuentes (zapatos rotos + ampollas vs. no había zapatos de su talla); el video dice solo «no le quedaban bien y le dieron ampollas». No se verificó la fecha exacta ni Olympedia. TikTok e Instagram programados. **YouTube sigue bloqueado por Zapier («throttled without retry», `billingTasksUsed:0`) también con la herramienta directa `youtube_upload_video`: pendientes de subir Mundial 1930 (12/12 18:00) y Bikila (13/12 14:00).** Primer cupo libre siguiente: 13/12 18:00 (la semana del 7/12 termina el 13/12; desde el 14/12 se reinician los topes de historia/ciencia).
| Isner–Mahut: partido más largo, Wimbledon 2010 (deporte, 18:00) | 13/12 18:00 | eBgGeK0x3Ck | 6b1449ce86da7303ab359935 | 6b1449d086da7303ab359942 |
- 05/12 16:20: Isner–Mahut (gancho: 11 h 5 min y marcador que se detuvo en 47-47), cupo 13/12 18:00 (deporte; semana del 7/12 sin cupo para historia/ciencia). Fuentes: Olympics.com y Tennis Majors; verificación buena (cifras coinciden; aces 113 y 103 solo de Tennis Majors). TikTok e Instagram programados. **YouTube sigue bloqueado (Zapier throttled, 5 intentos entre 14:55 y 16:15, `billingTasksUsed:0`).** Videos pendientes de subir a YouTube: Mundial 1930 (12/12 18:00), Bikila (13/12 14:00), Isner–Mahut (13/12 18:00). Con esto la semana del 7/12 queda completa hasta el 13/12 18:00. Primer cupo libre siguiente: 14/12 14:00 (semana nueva: topes de historia/ciencia/ingeniería se reinician; deporte si no hay otro ese día).
| Hubble: espejo defectuoso y anteojos COSTAR (astronomía/ingeniería, 14:00) | 14/12 14:00 | zF2qkDqBw0U | 6b14fb80e6494d15437bf7ef | 6b14fb82dcdd72cbab383f6b |
- 06/12 03:15: **Zapier volvió a funcionar** (el bloqueo «throttled» duró del 5/12 14:55 a ~06/12 03:10). Se subieron a YouTube los tres pendientes: Mundial 1930 (77TB9mQN-tQ, 12/12 18:00), Bikila (S1gOtRSDkX4, 13/12 14:00) e Isner–Mahut (eBgGeK0x3Ck, 13/12 18:00), todos privados con publishAt. Cuando falle Zapier de nuevo: reintentar cada ~15 min y no dejar de producir; TikTok/Instagram no dependen de Zapier.
- 06/12 03:15: Hubble (gancho: «salió borroso y le pusieron anteojos»), cupo 14/12 14:00 (semana nueva; 1.º de ciencia/astronomía de la semana del 14/12). Fuentes: NASA Science y ESA/Hubble; verificación media-buena (la causa difiere: NASA dice lente mal separada 1,3 mm; ESA «instrumento de medición»). No se incluyó el tamaño en micras. Primer cupo libre siguiente: 14/12 18:00 (deporte: ≥1 por día).
| Wilt Chamberlain: 100 puntos sin televisión (deporte, 18:00) | 14/12 18:00 | HeSGRbpmVTs | 6b14fdafffea745ec2593b32 | 6b14fdb17d74ee82ab005d62 |
- 06/12 04:00: Wilt Chamberlain (gancho: 100 puntos y casi nadie lo vio), cupo 14/12 18:00 (deporte; 14/12 ya tiene ciencia a las 14:00). Fuentes: NBA.com y History.com; verificación buena. Hay una grabación de radio parcial que ninguna fuente consultada menciona; el video no habla de radio. Se quitó del plano 5 el marcador final (169-147) por velocidad de voz; sí está en el Word y en la descripción de YouTube. Primer cupo libre siguiente: 15/12 14:00 (deporte si no hay otro ese día; historia/ciencia lleva 1 en la semana del 14/12).
| Mecanismo de Antikythera (historia/ciencia, 14:00) | 15/12 14:00 | PENDIENTE (Zapier throttled) | 6b1503c84f6b8a2df3fdfc45 | 6b1503cb29c4006cfe02c656 |
- 06/12 05:30: Antikythera (gancho: máquina de engranajes de hace 2000 años en un naufragio), cupo 15/12 14:00 (2.º de historia/ciencia de la semana del 14/12; Hubble fue el 1.º). Fuentes: Scientific American, Linda Hall Library y Euronews (20/07/2026); verificación media (cifras de engranajes y fecha varían entre fuentes; el video dice «unos treinta» y «hacia el siglo dos antes de Cristo»). TikTok e Instagram programados. **YouTube: Zapier «throttled» otra vez a las 05:25 y 05:30 (había funcionado 03:10–04:00 para 5 subidas seguidas): el bloqueo parece intermitente, posiblemente por límite de subidas por hora.** Pendiente de subir: Antikythera (15/12 14:00). Primer cupo libre siguiente: 15/12 18:00 (deporte; 15/12 14:00 es historia/ciencia).
| Maradona: gol del siglo, Azteca 1986 (deporte, 18:00) | 15/12 18:00 | PENDIENTE (Zapier throttled) | 6b15cd11a0c34587278706f0 | 6b15cd125ef1d5e2993e9eb8 |
| Bannister: milla bajo cuatro minutos, Oxford 1954 (deporte/historia, 14:00) | 16/12 14:00 | PENDIENTE (Zapier throttled) | 6b163970f5f80665d2351fc0 | 6b1639729a922e3fbb06ab69 |
| Brinicle: dedo de hielo bajo el mar (ciencia, 18:00) | 16/12 18:00 | PENDIENTE (Zapier throttled) | 6b179789878d129d8541ab96 | 6b17978a89d93d7fd5c40ee7 |
| Jesse Owens: 45 minutos en Ann Arbor 1935 (deporte/historia, 14:00) | 17/12 14:00 | PENDIENTE (Zapier throttled) | 6b179bdf363cd20c9ac2b368 | 6b179be09f4b56a2d2318b0c |
- 06/12 18:05: Maradona (gancho: 11 segundos y gol del siglo, en el Azteca), cupo 15/12 18:00 (deporte; 15/12 14:00 es Antikythera). Fuentes: ESPN, FIFA y Goal.com; verificación media-buena (la lista de rivales superados difiere entre fuentes: el video dice «varios ingleses»; no hay distancia ni toques). TikTok e Instagram programados. **YouTube sigue con Zapier «throttled» (reintentos 04:30 y 18:00 del 6/12). Pendientes de subir: Antikythera (15/12 14:00) y Maradona (15/12 18:00).** Primer cupo libre siguiente: 16/12 14:00 (historia/ciencia lleva 2 en la semana del 14/12; deporte si no hay otro ese día).
- 07/12 01:45: Bannister (gancho: corrió tras un turno en el hospital, con viento fuerte), cupo 16/12 14:00 (deporte; 16/12 aún sin deporte; la semana del 14/12 lleva 2 de historia/ciencia). Fuentes: World Athletics (70 años) y HISTORY; verificación buena (3:59,4; parciales; liebres; 46 días hasta Landy 3:57,9). No se incluyó la creencia médica de que era imposible (sin fuente). Siguiente cupo libre: 16/12 18:00.
- 08/12: Brinicle (gancho: dedo de hielo que baja y congela el fondo del mar), cupo 16/12 18:00 (ciencia natural; no cuenta como historia/ingeniería/astronomía). Fuentes: Discover Wildlife y Wikipedia; verificación media-buena (sin velocidad de crecimiento ni lugar de filmación; no se dice). Siguiente cupo libre: 17/12 14:00 (deporte).
- 08/12: Jesse Owens (gancho: se cayó por una escalera y en 45 min batió tres récords), cupo 17/12 14:00 (deporte). Fuentes: World Athletics y Olympics.com; verificación media-buena: discrepan en el total de récords (6 vs 5+1 igualado) y en la hora de los 220 yardas, por eso el video dice «tres récords» y no da horas; la lesión de espalda solo la da Olympics.com. Siguiente cupo libre: 17/12 18:00. YouTube PENDIENTE (Zapier throttled): Antikythera, Maradona, Bannister, Brinicle y Owens.

- 07/12/2026 Re-locución (voz santa ajustada) de los 10 videos hechos antes del 05/12: videos nuevos en el repo (commit 9caa911; TikTok e Instagram leen por URL, sin cambios). YouTube reemplazado y viejo borrado en Phelps, Pisa, Javelina, Apolo 13 p2 y Curling. PENDIENTE por throttling de Zapier: Marie Curie (09/12 18:00), Kipchoge (10/12 14:00), Duplantis (10/12 18:00), Salida en falso (11/12 14:00), Quan Hongchan (11/12 18:00): subir nueva versión (mismos metadatos, raw URL con SHA 9caa911) y luego borrar el video viejo (IDs 3Mpd961K2LY, z8wzL6TdQRs, YLKA-2qYOok, oVgNgdm1ShE, CxzkjE3IStY). Las versiones viejas siguen programadas con la voz anterior hasta reemplazarlas.

- 08/12 Zapier volvió a funcionar: YouTube reemplazado con la voz nueva (viejo borrado) en Curie (-p-2EXkN5Tw), Kipchoge (cizKRfT1IQw), Duplantis (7_9SsLlGuiY), Salida en falso (KZ3D0dRVGNA) y Quan (V2PIAJXO4cM). PENDIENTE de subir a YouTube: Bannister (16/12 14:00), Brinicle (16/12 18:00), Antikythera (15/12 14:00) y Maradona (15/12 18:00).
- 08/12 16:45 ERROR corregido: el video «Gatos caen de pie: Marey 1894» (17/12 18:00) repetía el ya publicado `SUBIDO - Gatos caen de pie - 12-11-2026` (mismo tema, Marey 1894, paradoja del cuerpo rígido). Se borraron sus posts de TikTok e Instagram y se eliminó la carpeta; el cupo 17/12 18:00 queda libre. Causa: no se buscó el tema por palabra clave en las carpetas SUBIDO antes de elegirlo. Regla: antes de investigar un tema, buscar por palabras clave (gato, Marey, etc.) en `ls DatoPixel` y en el registro; solo seguir si no aparece.
- 08/12 23:30: YouTube subido (privado + publishAt) para Antikythera (QbNp33W9ijw), Maradona (8NgumKmDYdY), Bannister (FCBrjlgM0uk), Brinicle (Z5HST11guHI). Pendientes en YouTube: Owens (17/12 14:00) y Espiral NFL (17/12 18:00), por límite de Zapier.
- 08/12 23:30: nuevo video "Balón NFL espiral física Tim Gay" (deporte/física de la técnica), cupo 17/12 18:00, TT/IG programados (verificación media: 2 fuentes, UNL y OSTI). Se añadieron nombres a NOMBRES (tim, gay, willie, moss, richard, price, nebraska, american, journal, physics, nfl).

- 08/12 23:50: video "Saque flotante de voleibol" (deporte/física de la técnica), cupo 18/12 14:00, TT/IG programados (verificación media: Frontiers/PMC 2020 + ScienceDaily/Tsukuba 2019). Nombres añadidos a NOMBRES: tsukuba, asai. YouTube pendientes: Owens (17/12 14:00), Espiral NFL (17/12 18:00), Saque flotante (18/12 14:00). Siguiente cupo libre: 18/12 18:00.

- 09/12 00:10: video "Petricor, olor a lluvia" (ciencia/química), cupo 18/12 18:00, TT/IG programados (verificación media: Wikipedia + Smithsonian sobre estudio MIT 2015). Añadidos a NOMBRES: bear, joy, thomas, mit. YouTube pendientes: Owens (17/12 14:00), Espiral NFL (17/12 18:00), Saque flotante (18/12 14:00), Petricor (18/12 18:00). Siguiente cupo libre: 19/12 14:00 (deporte).

- 10/12 00:10: YouTube subido para Jesse Owens (ACDNfVbWplI). Nuevo video "Física del ollie (skate)" (deporte/física de la técnica, verificación buena: Exploratorium + SI + Physics World), cupo 19/12 14:00, TT/IG programados (6b1a16531ac0404456762949 / 6b1a1655854c97c81119a8af). Añadidos a NOMBRES: gelfand, ollie, education, dias, carvalho, vianna. YouTube pendientes: Espiral NFL (17/12 18:00), Saque flotante (18/12 14:00), Petricor (18/12 18:00), Ollie (19/12 14:00). Siguiente cupo libre: 19/12 18:00 (no deporte: hay dos deportes seguidos; ciencia/historia máx. 2/semana en 18:00).

- 10/12 00:25: YouTube subido (privado + publishAt) para Espiral NFL (HNao2389nzM), Saque flotante (XaBKkOwN50s), Petricor (XusQLgEWEmM) y Ollie (Iwp2v7lFRQs). Sin videos pendientes en YouTube. Siguiente cupo libre: 19/12 18:00.

- 10/12 00:55: video "Teflón (Plunkett 1938)" (ciencia/química, gancho: cilindro sin gas que pesaba igual), cupo 19/12 18:00, TT/IG programados (6b1a1b4ba26c83789f6740ba / 6b1a1b4ca26c83789f6740c7). Verificación buena: APS News + Science History Institute (marca 1945 y sartenes 1954 solo en APS). Añadidos a NOMBRES: plunkett, dupont, rebok, oak, ridge, teflon. YouTube PENDIENTE: Teflón (19/12 18:00). Siguiente cupo libre: 20/12 14:00 (deporte).

- 10/12 01:20: video "Berkoff: 35 m bajo el agua" (deporte/física de la técnica), cupo 20/12 14:00, TT/IG programados (6b1a1e02b2329ae8a14be9d6 / 6b1a1e03e965bffd60dc72db). Verificación buena: Swimming World + Wikipedia + The Conversation (cifras de profundidad/resistencia solo en The Conversation; el año del límite de 15 m difiere entre fuentes, no se cita). Añadidos a NOMBRES: berkoff, harvard, fina, daichi, suzuki. YouTube PENDIENTES: Teflón (19/12 18:00) y Berkoff (20/12 14:00). Siguiente cupo libre: 20/12 18:00 (no deporte).

- 12/12 03:10: YouTube subido (privado + publishAt) para Teflón (iiYkVPadF-Q) y Berkoff (qsR8ShLxJbw). Sin videos pendientes en YouTube. Siguiente cupo libre: 20/12 18:00 (no deporte).

- 12/12 04:10: video "Luciérnaga y la luz fría" (ciencia/química, gancho: luz tan fría que un foco destruiría su órgano luminoso), cupo 20/12 18:00; YouTube Or1FGYTzVk0, TT 6b1ce5bed5b461b2c05e4be6, IG 6b1ce5c0197041d7425df3ad. Verificación media (2 notas de Scientific American; no se leyó el artículo de Science; no se cita el ion ni el % de eficiencia). Sin pendientes en YouTube. Siguiente cupo libre: 21/12 14:00 (deporte; ya van 18/12-20/12 con 4 deportes en 5 cupos, 21/12 puede ser deporte o actualidad).

- 12/12 12:58 PFAS (actualidad, 13/12 16:00): programado en las 3 redes. Error: copié el video mientras mk_final aún escribía (truncado, 2 MiB) y la primera subida a YouTube falló; lección: verificar con ffprobe la duración de video.mp4 antes de subir. Verificación media-buena (ASU 19/10 + ScienceDaily 7/12; PNAS no leído).

- 12/12 16:00 Bumerán (deporte/física, gancho: palo curvo que vuelve a la mano), cupo 21/12 14:00. Fuentes: Penn State (Maughmer) y HyperPhysics; verificación media (sin cifras). Video verificado con ffprobe antes de subir.

- 12/12 16:30 Deep Blue vs Kasparov (historia/tecnología, gancho: jugada sin sentido por un error), cupo 21/12 18:00. Fuentes: NPR, NBC, IBM; verificación media (testimonio de Campbell; el equipo de Kasparov lo niega). YouTube PENDIENTE (throttled): reintentar con SHA 29a18cc9e7b57b9212d64815dd63079cf592735b, publish_at 2026-12-21T18:00:00-03:00.

- 13/12 20:40 Jabalina (Uwe Hohn, deporte), cupo 22/12 14:00. World Athletics y Olympics.com (discrepan 3 vs 4 cm: el video dice «unos centímetros»). Deep Blue subido a YouTube (vQm1PcLijmc). YouTube de la jabalina pendiente: SHA 9ec4cdeb6fe731ef4bc1f0c65bb8c72050950583, publish_at 2026-12-22T14:00:00-03:00.
- 13/12 20:45 Jabalina subida a YouTube (rJvObA9hmC0). Sin pendientes de YouTube. Siguiente cupo libre: 22/12 18:00.

- 13/12 21:30 Enigma (historia, 2.º de la semana 21/12), cupo 22/12 18:00. Fuentes: Wikipedia (Cryptanalysis of the Enigma) y Mental Floss; verificación buena. Programado en las 3 redes. Siguiente cupo libre: 23/12 14:00 (deporte).

- 13/12 22:10 Billar regla de 90° (deporte), cupo 23/12 14:00. Fuentes: wiki MIT y arXiv (Kim, modelo teórico); la página de Colorado State no abrió; verificación buena. Programado en las 3 redes. Siguiente cupo libre: 23/12 18:00 (≤1 más de historia/ingeniería/videojuegos esta semana, o actualidad).

- 14/12 01:30 Bobsled (deporte), cupo 23/12 18:00. Fuentes: Goff (Smithsonian/PBS, misma nota) + Univ. de Nebraska (cita de Tim Gay); verificación media. Programado en las 3 redes. Siguiente cupo libre: 24/12 14:00 (deporte); la semana 21/12 ya tiene 2 de historia (Deep Blue, Enigma).

- 14/12 09:50 Olas/surf (deporte), cupo 24/12 14:00. Fuentes: LibreTexts, SurferToday, NPR (Nazaré 2013); verificación buena/media. TT/IG programados. YouTube PENDIENTE (throttled): SHA f6ce9533a7da1878e04eb7b9b3fda393c9f8d93c, publish_at 2026-12-24T14:00:00-03:00, título 'Por qué se rompen las olas? La física del surf #Shorts' (descripción en docx).

- 15/12 20:30 ERROR: dos videos repetían temas ya publicados: Bumerán (original 15/11) y Jabalina Uwe Hohn (original 08/12, carpeta escrita «Javelina»). El chequeo no los detectó por variantes ortográficas. Corrección: borrados sus TikTok/IG programados (6b1d909c…, 6b1d909e…, 6b1f2a8e…0e, 6b1f2a8e…17); sus videos de YouTube (N73u4Dh_674 y rJvObA9hmC0) siguen programados y deben eliminarse en Studio (la conexión de YouTube ya no está disponible en esta sesión). `scripts/tema_existe.sh` ahora tolera b/v y j/g. Cupos libres: 21/12 14:00 y 22/12 14:00 (TikTok/IG).
- 15/12: YouTube de «olas» subido (RbbJlaSHaCI, 24/12 14:00). Primeros comentarios de Instagram puestos (Windsor create_comment) en los 34 reels públicos desde el 27/11 que tenían 0 comentarios (ids en Windsor, no se listan aquí). Los reels de 14/12 en adelante se comentan al salir.
- 15/12: la conexión de YouTube (Zapier/Windsor) no aparece en esta sesión; los videos de 24/12 18:00 en adelante no pueden subirse a YouTube hasta reconectarla.

- 15/12: Video «Arquería, paradoja del arquero» (21/12 14:00, deporte). TikTok 6b21cd3431a6c9a9f71bfc1c, Instagram 6b21cd3647fc9e3cfce2a00b. YouTube pendiente (sin conexión). Cifras (13 ms, 85 Hz, >200 km/h) de un arco medido; verificación media en cifras, buena en mecanismo.

- 16/12: Video «Hockey slapshot» (22/12 14:00, deporte). TikTok 6b22fe04e5cfdbaf3849b04d, Instagram 6b22fe05dd28c7616160caff. YouTube sigue sin conexión (Windsor solo muestra instagram). Cupos TT/IG cubiertos hasta 24/12 14:00; siguiente libre: 24/12 18:00.

- 16/12: Video «Pit stop F1 1,80 s» (24/12 18:00, deporte). TT 6b230020d7b7bb1d65e21d7e, IG 6b2300226e7c57b343ded624. YouTube pendiente. Plan pedido por el usuario: 25/12 Navidad (14:00 renos UV/nariz de Rodolfo; 18:00 copos de nieve), 30/12 fuegos artificiales + calendario de Julio César, 31/12 segundo intercalar + un deporte.

- 16/12: Video «Renos, ojos y ultravioleta» (Navidad, 25/12 14:00). TT 6b2301c5a2253200ceee4470, IG 6b2301c623818d0487df8464. YouTube pendiente. Falta: 25/12 18:00 copos de nieve, 30/12 y 31/12.

- 16/12: Video «Copos de nieve» (Navidad, 25/12 18:00). TT 6b230e4101a5bd4f32b6875f, IG 6b230e42455ef78b63d37638. YouTube pendiente. Nota técnica: escenas con muchos puntos (copos) tardan ~25 min en renderizar con 2 CPU; para 30/12 y 31/12 usar escenas ligeras o renderizar de a pocas en paralelo. Falta: 30/12 y 31/12 (14:00 y 18:00).

- 18/12: Zapier YouTube vuelve a funcionar. Subidos (privado + publishAt): arquería VLn4TNHcwtE (21/12 14:00), hockey 0J0xlefDTvY (22/12 14:00), pit stop LyykdmZU4ig (24/12 18:00), renos 88lcGr7HW28 (25/12 14:00), copos ChgMWL8Jp0w (25/12 18:00). Pendiente en YouTube: borrar duplicados N73u4Dh_674 y rJvObA9hmC0 (el usuario, en Studio; se podría intentar por API mutating). Fuegos artificiales (30/12 14:00) en render.

- 18/12: Fuegos artificiales (30/12 14:00): TT 6b24abfa878f4a08bf7da8be, IG 6b24abfccf06808bed3faf54. Calendario Julio César (30/12 18:00, historia 1/2 de la semana): TT 6b24b215eb8976294d30ef7e, IG 6b24b218eb8976294d30ef83. YouTube de ambos PENDIENTE: Zapier devuelve "throttled without retry" repetidamente; reintentar más tarde (usar SHA ac088a7 y ed3ae15). Nota: escenas con >400 puntos tardan >30 min; usar pocos puntos grandes.

- 18/12: Biles Yurchenko doble pica (31/12 14:00, deporte): TT 6b258d39382556a63d29b59c, IG 6b258d3b382556a63d29b5a7. YouTube pendiente (throttled; SHA 104708d). Falta 31/12 18:00 segundo intercalar (actualidad: CGPM 15/10/2026 acordó fin de segundos intercalares desde 20/05/2027; fuentes Euronews, Al Jazeera, Wikipedia).

- 18/12: Segundo intercalar (31/12 18:00, actualidad): TT 6b258f341999e74986d3bab2, IG 6b258f36aec4b13939c1a654 (SHA 782ce39). Plan de Navidad/Año Nuevo completo en TT/IG hasta 31/12 18:00. YouTube PENDIENTE para 30/12 14:00 (SHA ac088a7), 30/12 18:00 (ed3ae15), 31/12 14:00 (104708d), 31/12 18:00 (782ce39): Zapier "throttled" persistente; reintentar. Siguiente análisis: 31/12.
- 19/12 03:30: nuevo video "Roberto Carlos tiro libre 1997" (deporte/física, verificación media-buena: NBC + Physics World), cupo 01/01/2027 14:00.
- 19/12 03:40: Roberto Carlos: YouTube 67saauOwwd0, TT 6b26207c36881a0e5ceb606c, IG 6b26207ed4344e8b5c13df17 (SHA 72e67e7). YouTube pendiente aún: fuegos, calendario, Biles, segundo intercalar (Zapier 429 con espera 60 s).
- 19/12 04:00: YouTube subido: Roberto Carlos (67saauOwwd0) y Fuegos (qI8XzG9v-hA). Pendientes (Zapier 429/throttled): Calendario Julio César (30/12 18:00), Biles (31/12 14:00), Segundo intercalar (31/12 18:00).
- 19/12 18:50: nuevo video "Champán burbujas física" (ciencia/física, verificación buena: Physics World + Scientific American), cupo 01/01/2027 18:00. Gatos caen de pie descartado por duplicado (tema_existe). YouTube pendiente: Calendario, Biles, Segundo intercalar, Champán (Zapier throttled).
- 19/12 19:10: nuevo video "Penal 11 metros arquero reacción" (deporte/física, verificación media-buena: PMC + Phys.org; <0,5 s es cálculo propio), cupo 02/01/2027 14:00.
- 19/12 19:20: Penal TT 6b26fc9dae97ce518023b5bf, IG 6b26fc9eae97ce518023b5c9 (SHA c3d0da3). Champán TT 6b26f9515202892efc1a2d8a, IG 6b26f953317b2f2552211656. YouTube pendiente: Calendario, Biles, Segundo intercalar, Champán, Penal (throttled).
- 19/12 19:45: nuevo video "Pulpo tres corazones sangre azul" (ciencia/biología, verificación buena: Smithsonian + Live Science), cupo 02/01/2027 18:00.
- 19/12 19:55: Pulpo TT 6b27007510c5f80223b25711, IG 6b270077cd73dfeb4d85a0d8 (SHA d537b7b). YouTube pendiente (throttled): Calendario, Biles, Segundo intercalar, Champán, Penal, Pulpo.
- 20/12 00:10: nuevo video "Boxeo fuerza del golpe" (deporte/biomecánica, verificación media: Frontiers 2022 con 16 boxeadores + Notre Dame; no se leyó el texto completo), cupo 03/01/2027 14:00. Se añadió 'newtons' a kokoro_es.
- 20/12 00:20: Boxeo TT 6b2787457c5aac13bfb5b601, IG 6b278746ae2a8381944756ca (SHA 9474947). YouTube pendiente: Calendario, Biles, Segundo intercalar, Champán, Penal, Pulpo, Boxeo (429/throttled).
- 20/12 00:30: YouTube subido: Calendario Julio César (Q7vei1LG4lg). Pendientes: Biles, Segundo intercalar, Champán, Penal, Pulpo, Boxeo.
- 20/12 05:30: nuevo video "Flamencos color rosado" (ciencia/biología, verificación media: Smithsonian National Zoo + Live Science), cupo 03/01/2027 18:00. YouTube Biles aún throttled a las 05:00.
- 20/12 05:40: Flamencos TT 6b278c5b25a8468c246bb623, IG 6b278c5d25a8468c246bb627 (SHA 13e737f). YouTube pendiente: Biles, Segundo intercalar, Champán, Penal, Pulpo, Boxeo, Flamencos.
- 21/12 03:30: nuevo video "Béisbol bateador reacción" (deporte/física, verificación buena: Exploratorium + Tufts), cupo 04/01/2027 14:00. Trabajo en ~/work/by (prefijo by) para no pisar ~/work/bb de un video anterior; el bateador queda recortado en el borde derecho del encuadre.
- 21/12 03:50: Béisbol TT 6b28c12349b79f4d3d2f3c9c, IG 6b28c12549b79f4d3d2f3ca8 (SHA a33a708). YouTube subido: Biles (mtZdxfK40GA). Pendientes YouTube: Segundo intercalar, Champán, Penal, Pulpo, Boxeo, Flamencos, Béisbol.
- 21/12 03:55: YouTube subido: Segundo intercalar (SfX04ZmmOCo). Pendientes: Champán, Penal, Pulpo, Boxeo, Flamencos, Béisbol.
- 21/12 04:00: YouTube subido: Champán (gKkr8uHKOT4). Pendientes: Penal, Pulpo, Boxeo, Flamencos, Béisbol.
- 21/12 04:05: YouTube subido: Penal (qdvxB0nqE2s). Pendientes: Pulpo, Boxeo, Flamencos, Béisbol.
- 21/12 04:15: YouTube Pulpo throttled otra vez; pendientes: Pulpo, Boxeo, Flamencos, Béisbol (cupos 02-04/01).
- 21/12 15:20: Rayo (04/01 18:00) listo: TT/IG programados; YouTube pendiente (Zapier throttled). Pendientes YouTube: Pulpo, Boxeo, Flamencos, Béisbol, Rayo. SHA e3dbfbe. Fuentes NOAA NESDIS/NSSL (temperatura difiere: 30.000 °C vs ≈10.000 °C; guion dice 'puede alcanzar').
- 21/12 16:10: Magnesia escalada (deporte), cupo 05/01 14:00. Fuentes: Clarke 2024 (resumen), PMC5841679 (n=9); verificación media, evidencia mixta declarada.
- 21/12 16:20: Magnesia TT/IG programados (05/01 14:00). YouTube Pulpo sigue throttled. Pendientes YouTube: Pulpo, Boxeo, Flamencos, Béisbol, Rayo, Magnesia.
- 21/12 20:40: Piel de gallina (ciencia/biología), cupo 05/01 18:00. Fuentes NIH + HSCI (estudio en ratones, Cell 2020); verificación media-alta.
- 21/12 20:55: Piel de gallina TT/IG programados (05/01 18:00). YouTube sigue throttled. Pendientes YouTube: Pulpo, Boxeo, Flamencos, Béisbol, Rayo, Magnesia, Piel de gallina.
- 21/12 21:30: Remo pala grande 1991 (deporte), cupo 06/01 14:00. Fuentes: Concept2, Hear the Boat Sing, Seiler PMC4535247; verificación media (afirmación de fabricante marcada).
- 21/12 21:45: Remo TT/IG programados (06/01 14:00). YouTube Pulpo SUBIDO (O8BGuP5yIGU). Pendientes YouTube: Boxeo, Flamencos, Béisbol, Rayo, Magnesia, Piel de gallina, Remo.
- 21/12 22:05: YouTube subidos: Pulpo O8BGuP5yIGU, Boxeo lyRWFvy7gy4, Flamencos GvNtXMDutnE, Béisbol M5xLNUP5cR8, Rayo gUrTs4uyngU. Throttled de nuevo en Magnesia. Pendientes YouTube: Magnesia, Piel de gallina, Remo.
- 21/12 23:10: Camaleón (ciencia/biología), cupo 06/01 18:00. Fuentes: Teyssier 2015 (PMC) + UNIGE; verificación alta.
- 22/12 02:30: Camaleón TT/IG programados (06/01 18:00). YouTube throttled. Pendientes YouTube: Magnesia, Piel de gallina, Remo, Camaleón.
- 22/12 02:55: Esgrima puntuación eléctrica (deporte), cupo 07/01 14:00. Fuentes Atlas Obscura + Olympics.com; fechas discrepan (guion cubre ambas).
- 22/12 03:10: Esgrima TT/IG programados (07/01 14:00). YouTube throttled. Pendientes YouTube: Magnesia, Piel de gallina, Remo, Camaleón, Esgrima.
- 22/12 10:20: Auroras (ciencia/espacio), cupo 07/01 18:00. Fuentes NASA + NOAA SWPC; rangos de altura difieren (guion usa NASA).
- 22/12 10:35: Auroras TT/IG programados (07/01 18:00). YouTube throttled. Pendientes YouTube: Magnesia, Piel de gallina, Remo, Camaleón, Esgrima, Auroras.
- 22/12 11:20: Halterofilia Talakhadze (deporte), cupo 08/01 14:00. Fuente Olympics.com x2; escena 6 ilustrativa.
- 22/12 11:35: Halterofilia TT/IG programados (08/01 14:00). YouTube throttled. Pendientes YouTube: Magnesia, Piel de gallina, Remo, Camaleón, Esgrima, Auroras, Halterofilia.
- 22/12 18:50: Abejas (danza del meneo) TT/IG programados 08/01 18:00 (SHA cb49407). YouTube sigue throttled; pendientes: Magnesia, Piel de gallina, Remo, Camaleón, Esgrima, Auroras, Halterofilia, Abejas.
- 23/12 14:15: Magnesia subida a YouTube (Z8XoIv5zoTM, privado + publishAt 05/01 14:00).
- 23/12 14:30: YouTube subidos: Piel de gallina _e0Fduo9hyY, Remo tIT9yDD4u00, Camaleón EdHJ0P6WQ9s, Esgrima HjBjqGKiEqI. Throttled de nuevo en Auroras. Pendientes YouTube: Auroras, Halterofilia, Abejas.
- 23/12 21:10: Bolt 9,58 (deporte), cupo 09/01 14:00, TT/IG programados (SHA 5ffe6f8). Fuentes Physics Today + SBS; verificación media (modelo). Pendientes YouTube: Auroras, Halterofilia, Abejas, Bolt (throttled).
- 23/12 21:35: Mareas (ciencia, NOAA+NASA, verificación alta), cupo 09/01 18:00, TT/IG programados (SHA 75993b1). YouTube: 429/throttled; pendientes Auroras, Halterofilia, Abejas, Bolt, Mareas.
- 23/12 22:20: Apnea Molchanov 136 m (deporte), cupo 10/01 14:00, TT/IG programados (SHA dbc1af9). Fuentes Guinness + MySwimPro; verificación media. YouTube 429; pendientes Auroras, Halterofilia, Abejas, Bolt, Mareas, Apnea.
- 24/12 01:50: EXTRA pedido por el usuario: Mapocho contaminación (actualidad), 24/12 08:00, TT/IG programados (SHA 1aee59d). Fuentes Infobae/EFE, Chicureo Hoy, Chilevisión; verificación media; hechos en desarrollo. YouTube 429, pendiente (publish_at 24/12 08:00 puede vencerse: si no sube antes, subir como privado con nuevo publishAt). Pendientes YouTube: Mapocho, Auroras, Halterofilia, Abejas, Bolt, Mareas, Apnea.
- 24/12 10:35: Mapocho: TikTok publicado 08:00; YouTube subido Z65HkVmBPGI (publishAt 24/12 12:00). Throttled en Auroras. Pendientes YouTube: Auroras, Halterofilia, Abejas, Bolt, Mareas, Apnea.
- 24/12 19:00: Deep Blue vs Kasparov (historia/tecnología, IBM+History.com, verificación alta), cupo 10/01 18:00, TT/IG programados (SHA 31a1a8b). YouTube throttled; pendientes: Auroras, Halterofilia, Abejas, Bolt, Mareas, Apnea, Deep Blue. Siguiente: 11/01 14:00 deporte.
- 24/12 23:50: Balón de rugby ovalado (deporte/historia, World Rugby Museum + Rugby World, verificación media-alta), cupo 11/01 14:00, TT/IG programados (SHA 0da4f38). YouTube 429; pendientes: Auroras, Halterofilia, Abejas, Bolt, Mareas, Apnea, Deep Blue, Rugby. Siguiente: 11/01 18:00 (ciencia/actualidad).
- 25/12 21:00: Penicilina Fleming (historia/ciencia, PBS+Science History Institute, verificación alta), cupo 11/01 18:00, TT/IG programados (SHA db03503). Marie Curie/radio descartado (ya existe 04/12). YouTube 429; pendientes: Auroras, Halterofilia, Abejas, Bolt, Mareas, Apnea, Deep Blue, Rugby, Penicilina. Siguiente: 12/01 14:00 deporte.
- 26/12 17:00: Clap skate (deporte, ISU+Sportscience, verificación media-alta), cupo 12/01 14:00, TT/IG programados (SHA 13b5f3f). YouTube 429; pendientes: Auroras, Halterofilia, Abejas, Bolt, Mareas, Apnea, Deep Blue, Rugby, Penicilina, Clap skate. Siguiente: 12/01 18:00.
- 26/12 19:00: Grafeno (ciencia, Nobel Prize+Physics Today, verificación alta), cupo 12/01 18:00. Siguiente: 13/01 14:00 deporte.
- 26/12 19:20: Grafeno TT/IG programados (SHA 4073e27). YouTube 429; pendientes: Auroras, Halterofilia, Abejas, Bolt, Mareas, Apnea, Deep Blue, Rugby, Penicilina, Clap skate, Grafeno. Siguiente: 13/01 14:00 deporte.
- 28/12 02:30: Triatlón/primer Ironman (deporte, Active.com+Stars and Stripes, verificación media-alta), cupo 13/01 14:00.
- 28/12 02:45: Ironman TT/IG programados (SHA 8a9d087). YouTube 429; pendientes: Auroras, Halterofilia, Abejas, Bolt, Mareas, Apnea, Deep Blue, Rugby, Penicilina, Clap skate, Grafeno, Ironman. Siguiente: 13/01 18:00 (ciencia/actualidad).
- 28/12 04:00: Superconductividad Onnes (ciencia, Physics Today+Argonne, verificación media-alta), cupo 13/01 18:00.
- 28/12 04:20: Superconductividad TT/IG programados (SHA 49111e4). YouTube 429; pendientes: Auroras, Halterofilia, Abejas, Bolt, Mareas, Apnea, Deep Blue, Rugby, Penicilina, Clap skate, Grafeno, Ironman, Superconductividad. Siguiente: 14/01 14:00 deporte.
- 28/12 05:30: Maillot amarillo Tour 1919 (deporte, Smithsonian+Ohio State Origins, verificación media), cupo 14/01 14:00.
- 28/12 05:45: Maillot amarillo TT/IG programados (SHA 9fac52c). YouTube 429; pendientes: Auroras, Halterofilia, Abejas, Bolt, Mareas, Apnea, Deep Blue, Rugby, Penicilina, Clap skate, Grafeno, Ironman, Superconductividad, Maillot. Siguiente: 14/01 18:00.
- 28/12 07:00: Diamantes/kimberlita (ciencia, GIA x2, verificación media-alta), cupo 14/01 18:00.
- 28/12 07:20: Diamantes TT/IG programados (SHA fc0df55). YouTube 429; 15 pendientes (Auroras…Maillot, Diamantes). Siguiente: 15/01 14:00 deporte.
- 28/12 09:00: Bádminton 565 km/h (deporte, Guinness+Onmanorama+BWF, verificación media-alta), cupo 15/01 14:00.
- 28/12 09:15: Bádminton TT/IG programados (SHA f53f769). YouTube 429; 16 pendientes (Auroras…Diamantes, Bádminton). Siguiente: 15/01 18:00.
- 29/12 02:00: Neutrinos (ciencia, Fermilab x2, verificación media-alta; año de detección omitido por discrepancia), cupo 15/01 18:00.
- 29/12 02:20: Neutrinos TT/IG programados (SHA 4aaf3de). YouTube 429; 17 pendientes (Auroras…Bádminton, Neutrinos). Siguiente: 16/01 14:00 deporte. Análisis mensual vence 31/12.
- 29/12 18:30: Pelota de ping pong celuloide→plástico 2014 (deporte, ITTF + Table Tennis England, verificación alta), cupo 16/01 14:00.
- 29/12 19:10: YouTube subidos: Auroras rnM28eoI27w, Halterofilia UbM5ObQW7Yg (categoría 17), Abejas uesZASZmE0o, Bolt SJyCpm0oWAs. Pelota ping pong TT/IG pendientes de registrar; throttled otra vez. Pendientes YouTube: Mareas, Apnea, Deep Blue, Rugby, Penicilina, Clap skate, Grafeno, Ironman, Superconductividad, Maillot, Diamantes, Bádminton, Neutrinos, Ping pong.
- 29/12 21:00: Vidrio no es líquido (ciencia, Scientific American + Penn State, verificación alta), cupo 16/01 18:00.
- 29/12 21:20: Vidrio TT/IG programados (SHA 234a2b7). YouTube throttled; 15 pendientes (Mareas, Apnea, Deep Blue, Rugby, Penicilina, Clap skate, Grafeno, Ironman, Superconductividad, Maillot, Diamantes, Bádminton, Neutrinos, Ping pong, Vidrio). Siguiente: 17/01 14:00 deporte; análisis mensual vence 31/12.
- 29/12 20:00: Análisis mensual de diciembre (docs/analisis-mensual-2026-12.md): 66 videos medidos, deporte de física 493 vs récords 231, historia 0 de 15 sobre 500; 75 suscriptores, 62.038 vistas.
- 30/12 14:10: YouTube Mareas subido (5dLRhnJ2FgA). Pendientes: Apnea, Deep Blue, Rugby, Penicilina, Clap skate, Grafeno, Ironman, Superconductividad, Maillot, Diamantes, Bádminton, Neutrinos, Ping pong, Vidrio.
- 30/12: YouTube Apnea subido (np6QdmhGDaY). Quedan 13 pendientes (Deep Blue…Vidrio). /root/work ya no existe; metadata se lee del docx de cada carpeta.
- 30/12: YouTube Deep Blue subido (L4-IOTIuJKc).
- 30/12: YouTube Rugby subido (W7gK0RIWUM4).
- 30/12: YouTube Penicilina subido (GBOosA1MxPo).
- 30/12: Zapatillas placa de carbono (deporte, física del objeto), cupo 17/01 14:00. Fuentes CU Boulder + NPR; verificación media-alta. (Prefijo zp; Kokoro restaurado con pipeline/restaurar.sh.)
- 30/12: Zapatillas TT 6b3593183624638da728d14f, IG 6b35931a065b27b215bd4d42 (SHA 83f4e4b); YouTube Clap skate subido (pe5mNy5FKn0). YouTube pendientes: Zapatillas, Grafeno, Ironman, Superconductividad, Maillot, Diamantes, Bádminton, Neutrinos, Ping pong, Vidrio.
- 30/12: YouTube Grafeno subido (GQuONiBxukM).
- 01/01: YouTube Ironman subido (VMK75-6vtWI).
- 01/01: YouTube Superconductividad subido (rY0Spm6Lk3g).
- 01/01: YouTube Maillot subido (IsYTgA1-Ajc).
- 01/01: YouTube Diamantes subido (nBvGZ6XW9sI).
- 01/01: YouTube Bádminton subido (rD2Pmxgerbs).
- 01/01: YouTube Neutrinos subido (DLl86d3Qlbs).
- 01/01: YouTube Bádminton subido ya registrado; Ping pong 429 (throttle). Pendientes YouTube: Zapatillas, Ping pong, Vidrio.
- 01/01: Velcro De Mestral (ciencia/inventos, descubrimiento accidental), cupo 17/01 18:00. Fuentes WIPO + Wikipedia; verificación media (discrepancias omitidas). Prefijo vc.
- 01/01: Velcro TT 6b3754c440d1d485c4c08eac, IG 6b3754c540d1d485c4c08eb8 (SHA bcf8d6f). YouTube pendientes: Zapatillas, Velcro, Ping pong, Vidrio (throttle).
- 01/01/2027 10:30: **Análisis ampliado a las tres redes (YouTube, TikTok, Instagram) y directrices v2.** Resultados: YouTube 75 suscriptores (sin cambio desde el 29/12), 62.303 vistas; TikTok 31 seguidores (+20 en cinco semanas), 26.710 vistas, promedio 366; Instagram 6, 13.624 vistas, promedio 189. En YouTube: deporte de física 536 (10 de 19 ≥500), récord o persona 138 (0 de 14), historia/ingeniería/videojuegos 154 (0 de 12), actualidad 498; en TikTok el tema casi no importa (318 a 425). Hueco del 26 al 29/12 sin publicaciones en ninguna red: las vistas diarias de YouTube bajaron de ≈620 a ≈90. Cambios: directrices v2 (récord ≤1 por semana, historia ≤1 por semana, actualidad en cupo de 16:00, prueba de descubrimientos accidentales 1 por semana, regla de calendario sin huecos); aviso en `analisis-metricas-y-monetizacion.md`; `publicacion-automatica.md` actualizado. Proyecto sincronizado. Próxima revisión: 5/01/2027.
- 01/01/2027 05:00: **Decisión del usuario**: tercer video diario (16:00) desde el 1/01 hasta el 17/01 (17 videos), ajustados a las directrices v2; análisis **semanal, los domingos** (primero el 3/01); el agente actualiza las directrices sin preguntar e informa los cambios y puede agregar un tercer video cuando el análisis lo indique.
- 02/01 03:10: Post-it (descubrimiento accidental, Lemelson-MIT + NPR; verificación media-alta), tercer video del cupo 02/01 16:00 (el 01/01 16:00 ya pasó). No se encontró actualidad verificable de <10 días con dos fuentes (las listas de noticias repiten notas viejas); propuesta de regla: si no hay, el cupo pasa a descubrimiento accidental o deporte de física. Prefijo pi.
- 02/01 03:30: Post-it TT 6b3890e2c3f72d38d9d140a6, IG 6b3890e47a7525a37759592c (SHA bdf3ff8). YouTube 429. Pendientes YouTube: Post-it, Zapatillas, Velcro, Ping pong, Vidrio. Siguiente tercer video: 03/01 16:00 (deporte de física).
- 02/01: Cricket swing (deporte física; The Conversation + Physics World; verificación media, sin cifras), tercer video 03/01 16:00. Prefijo ck.
- 02/01 04:20: Cricket TT 6b38928b7a7525a377595e94, IG 6b38928dc3f72d38d9d146eb (SHA 64e1355). YouTube 429. **Cambio de directriz (informado al usuario)**: actualidad solo con noticia <10 días confirmada por dos fuentes; si no, el cupo de 16:00 va a descubrimiento accidental o deporte de física. Siguiente: 04/01 16:00.
- 02/01: Slinky (descubrimiento accidental; Smithsonian + Lemelson; verificación media-alta), tercer video 04/01 16:00. Prefijo sk.
- 02/01 05:00: Slinky TT 6b38943ce8ab5a66cb65ae90, IG 6b38943fe8ab5a66cb65aea7 (SHA de4a599). YouTube Velcro subido (aKuDSgPP6us) por error de orden (el más cercano era Post-it 02/01 16:00, que recibió 429: reintentar primero). Pendientes YouTube: Post-it (02/01 16:00, urgente), Cricket, Slinky, Zapatillas, Ping pong, Vidrio. Siguiente tercer video: 05/01 16:00.
