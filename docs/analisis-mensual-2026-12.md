# Análisis mensual de diciembre 2026 (hecho el 29/12/2026; ampliado el 1/01/2027 con las tres redes)

**Fuente**: API de YouTube (Zapier, 29/12/2026 ≈19:00 Santiago). Cubre **66 videos públicos del 25/11 al 25/12**; los de 26 al 29/12 aún no tenían datos o están programados. Clasificación de temas aproximada (hecha por título). Instagram y TikTok no se leyeron esta vez; las conclusiones por tema vienen solo de YouTube. Muestras pequeñas: diferencias menores a 30% son ruido.

## 1. Estado del canal (YouTube)

| Medida | 14/11 | 4/12 | 29/12 |
|---|---|---|---|
| Suscriptores | 29 | 59 | **75** |
| Vistas totales | ≈25.500 en 28 días | 46.596 | **62.038** |
| Videos | 38 (entre las 3 redes) | 53 | **103** |

- Del 4 al 29/12: +16 suscriptores (≈0,6 por día) y +15.442 vistas (≈620 por día). El ritmo de suscriptores bajó frente a noviembre (≈1,7 por día).
- Los 66 videos medidos suman 21.655 vistas: **promedio 328, mediana 171**; 17 pasaron de 500 y 17 quedaron bajo 100.
- Monetización (sección 2 del documento del 4/12, a verificar en la app): faltan **425 suscriptores** para el Nivel 1 y **≈3 millones de vistas de Shorts en 90 días**. Al ritmo actual (≈620 por día) serían ≈56.000 en 90 días, es decir ≈2% de esa meta. **La monetización no se alcanza con el ritmo actual**; la mejora debe venir de subir el piso de vistas por video, no de producir más.

## 2. Vistas por tipo de tema (YouTube)

| Tipo | Videos | Promedio | Mediana | ≥ 500 vistas |
|---|---|---|---|---|
| Actualidad (física, química, tecnología, noticia) | 7 | **502** | 527 | 4 de 7 |
| Deporte | 33 | 366 | 215 | 10 de 33 |
| Ciencia general | 11 | 346 | 170 | 3 de 11 |
| Historia, ingeniería y videojuegos | 15 | **150** | 105 | **0 de 15** |

**Deporte por subtipo (hipótesis del 8/12, ahora con 33 videos):**

| Subtipo | Videos | Promedio | Mediana | ≥ 500 vistas |
|---|---|---|---|---|
| Física de la técnica o del objeto (efecto, estela, ollie, saque flotante, surf, Fosbury, bumerán…) | 17 | **493** | 465 | **8 de 17** |
| Récord o historia de una persona (Beamon, Phelps, Kipchoge, Bikila, Wilt, Owens, Nadia…) | 16 | **231** | 130 | 2 de 16 |

- **Se confirma**: los deportes de física rinden el doble que los de récords o personas (493 frente a 231; 8 de 17 frente a 2 de 16). Una de las dos excepciones de récords es Mundial 1930 (1.003), que en realidad trata de un objeto (los dos balones).
- Los deportes antes del 8/12 promediaron 600 (7 videos) y desde el 8/12 303 (26 videos), porque desde esa fecha el cupo diario se llenó con muchas historias de récords.
- **Historia, ingeniería y videojuegos no tuvo ningún video sobre 500 vistas en 15 intentos** (máximo 407). Es el grupo más flojo y el que más cupo ocupó el 18:00.
- Actualidad sigue sobre el resto, pero con n = 7 y con dos excepciones flojas (Voyager parte 2, Mapocho 287): sigue siendo orientativo.
- Entre los mejores sin ser deporte: teflón 1.063 (descubrimiento accidental con un objeto cotidiano), Luna se aleja 916 y microondas parte 2 674.

## 3. Horario

| Franja | Videos | Promedio | Mediana |
|---|---|---|---|
| 14:00 | 30 | 298 | 165 |
| 18:00 | 29 | 317 | 170 |
| 16:00 (actualidad) | 6 | 538 | 531 |

Sin diferencia entre 14:00 y 18:00. Confirma lo del 4/12: **la hora no importa; importa el tema**. El 16:00 sube por ser actualidad, no por la hora.

## 4. Decisiones propuestas para enero (a aprobar por el usuario)

1. **Deporte: priorizar física de la técnica o del objeto** (efecto, aerodinámica, materiales, reglas que cambiaron un objeto) y **reducir los de récord o historia de una persona** a lo sumo 1 por semana, y solo si tienen un objeto o una regla de física. El mínimo de 1 deporte al día se mantiene.
2. **Historia, ingeniería y videojuegos: máximo 1 por semana** (la directriz decía 2) y solo con un objeto cotidiano o una paradoja; 0 de 15 sobre 500 vistas no justifica 2.
3. **Actualidad: mantener 1 a 2 por semana** solo de física, química o tecnología con un resultado concreto y menos de 10 días. Del 24/12 en adelante no se han hecho (los temas de enero se produjeron por adelantado); retomar cuando el calendario llegue a fechas actuales.
4. **Objetos cotidianos y descubrimientos accidentales** (estilo teflón) merecen otra prueba: 1 por semana.
5. **Calendario ya producido hasta el 17/01**: de los 9 deportes de enero, 5 son de física de la técnica o del objeto (Bolt y aire, balón de rugby, clap skate, ping pong, bádminton en parte) y 4 son de récord o historia (halterofilia, apnea, Ironman, maillot del Tour); se dejan como están por ser videos ya subidos al repo.

## 5. Servicios y riesgos

- **Zapier / YouTube**: las subidas siguen en tandas de 1 a 4 seguidas (29/12: cuatro seguidas con éxito) y luego «throttled» durante horas. **Quedan 15 videos sin subir a YouTube**; el primero, Mareas, sale el 9/01. Si un video no se sube antes de su hora, **no se publica en YouTube** (sí en TikTok e Instagram). Si el 6/01 siguen pendientes los de la primera semana, conviene que el usuario los suba a mano en YouTube Studio (programados a la hora indicada en cada `publicacion.md`).
- Halterofilia se subió con la categoría Deportes (17); el resto usa Educación (27). No afecta el alcance.
- Duplicados que el usuario debe borrar en YouTube Studio: **N73u4Dh_674 (Bumerán)** y **rJvObA9hmC0 (Jabalina)**.
- Primeros comentarios de Instagram pendientes desde el 14/12.

## 6. Próxima revisión: 5/01/2027

(1) Vistas de los videos del 26/12 al 2/01; (2) si los deportes de física mantienen ≈490 y los de récords ≈230; (3) subidas pendientes de YouTube; (4) leer Instagram y TikTok (no se leyeron en esta revisión); (5) confirmar los requisitos de monetización de YouTube que cambian el 1/02/2027.

---

# Ampliación del 1/01/2027: las tres redes y decisiones aplicadas

**Fuentes (1/01/2027 ≈06:00 a 10:00 Santiago)**: API de YouTube (Zapier), analíticas de TikTok e Instagram (Zernio, 25/11 al 31/12; 73 publicaciones por red). Los 66 videos de YouTube de la sección 2 son los mismos; con una clasificación por título algo más estricta los números por subtipo cambian poco. Muestras pequeñas: diferencias menores a 30% son ruido.

## A. Estado de las cuentas

| Red | Seguidores o suscriptores | Vistas de las publicaciones del 25/11 al 31/12 | Promedio por video (mediana) |
|---|---|---|---|
| YouTube | 75 (igual que el 29/12; +16 desde el 4/12) | 62.303 vistas totales del canal (+265 desde el 29/12) | 328 (171) en 66 videos |
| TikTok | 31 (11 el 23/11; **+20 en cinco semanas**) | 26.710 | **366 (393)**, 73 videos |
| Instagram | 6 (+2) | 13.624 | 189 (121), 73 videos |

- **TikTok es la red con más alcance y mejor piso**: casi todos los videos pasan de 200 vistas. Instagram rinde la mitad y con más azar (un video llegó a 1.228 y la mediana es 121).
- **La conversión es muy baja** en las tres redes: ≈0,1% de las vistas se convierte en seguidor (YouTube +16 por ≈15.400 vistas; TikTok +20 por 26.700). Interacción casi nula: 3 comentarios en YouTube y 5 en TikTok en más de 100 videos; los 44 de Instagram son en su mayoría propios (primeros comentarios).
- **Monetización de YouTube**: sin cambios (faltan ≈425 suscriptores y ≈3 millones de vistas de Shorts en 90 días; hoy ≈56.000). Confirmar el 1/02/2027 los requisitos nuevos.

## B. Lo que pasa con cada tema: solo en YouTube importa

Promedio de vistas por tipo de tema, videos del 25/11 al 25/12 (con al menos 6 días de vida):

| Tipo | YouTube (prom.; ≥500) | TikTok (prom.) | Instagram (prom.) |
|---|---|---|---|
| Deporte de física de la técnica o del objeto | **536; 10 de 19** | 411 | 279 |
| Deporte de récord o historia de una persona | **138; 0 de 14** | 318 | 214 |
| Actualidad (física, química, tecnología) | 498; 3 de 6 | 425 | 145 |
| Ciencia general | 316; 4 de 15 | 349 | 156 |
| Historia, ingeniería y videojuegos | **154; 0 de 12** | 401 | 147 |

1. **En YouTube la diferencia de tema es enorme (de 138 a 536); en TikTok es casi plana (318 a 425)**; en Instagram es ruido. Como YouTube es la red que monetiza, **el tema se decide por YouTube**; TikTok no penaliza ninguno.
2. **Se confirma con más fuerza lo del 29/12**: deportes de récord o persona, **0 de 14 sobre 500 vistas**; historia, ingeniería y videojuegos, **0 de 12**. Juntos son 26 de 66 videos (39% del cupo) y ninguno pasó de 500.
3. **Deportes de física**: 10 de 19 sobre 500 y mediana 514. Es el formato más estable del canal.
4. **Actualidad**: promedio 498, pero con n = 6 y dos débiles (Mapocho 287, Voyager). Sigue en prueba.
5. **La semana del 8 al 14/12 fue la peor (promedio 204, mediana 126)**: 8 de sus 15 videos eran deportes de récord o persona. La semana del 25/11 al 7/12 (430) y la del 15 al 21/12 (385) tuvieron más deporte de física y actualidad.
6. **El horario sigue sin importar** (14:00: 298; 18:00: 317).

## C. Hallazgos nuevos

- **Hueco del 26 al 29/12**: ni YouTube, ni TikTok ni Instagram tuvieron publicaciones esos cuatro días (solo hay videos hasta el 25/12 y desde el 30/12). Las vistas del canal pasaron de ≈620 por día a **≈90 por día** entre el 29/12 y el 1/01. Hay otros factores (fiestas y videos recientes que aún no acumulan vistas), pero **el canal vive de los videos nuevos**: cada hueco en el calendario se nota de inmediato.
- **Los videos de Navidad y Año Nuevo (25 al 31/12) rindieron poco** (de 29 a 159 vistas en YouTube, salvo surf 801): los de temporada no traen audiencia extra.
- **Los subidos a YouTube después de su hora** no se publican: la subida atrasada por Zapier sigue siendo el mayor riesgo operativo.

## D. Cambios aplicados a los documentos (1/01/2027)

1. `docs/directrices-vigentes.md` pasa a la **versión 2 (desde el 1/01/2027)**: deporte solo de física de la técnica o del objeto (récord o persona: máximo 1 por semana y con una regla física), historia, ingeniería y videojuegos: máximo 1 por semana, actualidad como cupo extra de las 16:00, nueva prueba de descubrimientos accidentales con objetos cotidianos y la regla **«nunca dejar un día sin publicar»**.
2. `docs/analisis-metricas-y-monetizacion.md`: aviso al inicio de que las reglas de las secciones 4, 10 y 12 están reemplazadas por las directrices v2.
3. El calendario ya producido hasta el 17/01 no se toca (5 deportes de récord o persona de enero se quedan como están).

## E. Próxima revisión: 5/01/2027 y luego semanal

(1) Vistas del 30/12 al 3/01 (primer fin de semana con la mezcla nueva); (2) subidas pendientes a YouTube (Ping pong 16/01, Vidrio 16/01, Zapatillas y Velcro 17/01); (3) prueba de descubrimientos accidentales (Velcro, teflón 1.064); (4) comprobar en la app los requisitos de monetización que cambian el 1/02/2027.
