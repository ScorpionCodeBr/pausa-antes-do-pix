# Pausa Antes do Pix — Diseño, Evidencias y Límites

## 1. El problema, con números y fuentes

La estafa financiera se volvió una experiencia de masas en Brasil:

- **24 millones de víctimas** de estafas financieras en 12 meses (jul/2024–jun/2025), con pérdidas estimadas en **~R$ 29 mil millones** — Foro Brasileño de Seguridad Pública (FBSP) y Datafolha, encuesta divulgada en 2025.
- **El 44% de las personas mayores** ya sufrió al menos un intento de estafa — relevamiento Febraban, divulgado en 2025.
- Del dinero confirmado como fraude en Pix en 2025, el Mecanismo Especial de Devolución (MED) devolvió solo **R$ 696 millones de R$ 7.770 millones** — estadísticas del Banco Central de Brasil, compiladas en 2026 a partir de los datos oficiales de 2025. Es decir: **recuperar es la excepción; no caer es la regla** — y por eso este proyecto es de prevención y primera respuesta, no de recuperación.

Las estafas más comunes no son técnicamente sofisticadas: son teatro. Una llamada de la "central de seguridad", un familiar de número nuevo, una factura cambiada, un alquiler demasiado barato, un "familiar en apuros". Todas usan los mismos ingredientes: **prisa, secreto, miedo y un pedido de pago o de código**. Quien reconoce los ingredientes reconoce la estafa — y reconocer se entrena.

## 2. Qué construye el proyecto

### 2.1. Simulador de estafas (entrenamiento seguro)

Historias ramificadas, **100% ficticias y rotuladas como entrenamiento**, que corren en el navegador: la falsa central de seguridad, el familiar de número nuevo, la factura cambiada, el falso alquiler y el familiar en apuros (secuestro virtual). La persona elige, se equivoca sin perder nada y lee, en cada paso, **cuál era la señal de estafa** en ese mensaje. Personajes, nombres, números e importes son inventados para el entrenamiento.

### 2.2. Verificador de mensajes — 100% local

La persona pega un mensaje sospechoso y recibe una puntuación de **señales de estafa**, con la explicación de cada señal en lenguaje simple. El verificador corre **enteramente en el dispositivo** (JavaScript en esta página, sin servidor): **nada de lo pegado sale del dispositivo** — no hay cuenta, no hay envío, no hay registro. La implementación de referencia en Python, cubierta por pruebas, documenta los mismos patrones.

**El verificador señala indicios; no da veredictos.** Una puntuación alta significa "detente y verifica por un canal oficial". Una puntuación baja **no** significa "es seguro": significa solo que las señales conocidas no aparecieron.

### 2.3. Tarjeta de acción del MED

Si la estafa ya ocurrió, los primeros minutos valen más que los próximos 80 días. La tarjeta resume, en lenguaje simple: impugnar **inmediatamente** en la app del propio banco y pedir la apertura del **MED** (Mecanismo Especial de Devolución, Reglamento del Pix, Resolución BCB nº 1/2020); el pedido puede hacerse en **hasta 80 días** desde la fecha del Pix, pero la chance de bloqueo depende de las primeras horas; el análisis de las instituciones lleva hasta 7 días y, habiendo saldo bloqueado y fraude confirmada, la devolución ocurre en hasta 11 días desde la impugnación; desde feb/2026 el MED 2.0 (Resolución BCB nº 493/2025) rastrea el dinero también en las cuentas siguientes. Guardar las pruebas (capturas de la conversación, el número, el comprobante, el protocolo) y, si el banco niega o no responde, reclamar a la defensoría y después al Banco Central. **El MED no garantiza devolución**: depende de que haya saldo en las cuentas rastreadas.

## 3. Las señales y sus pesos (verificador)

| Señal | Peso | Por qué |
|---|---|---|
| Pedido de mover dinero a una "cuenta segura" / "Pix de seguridad" | 30 | El banco nunca pide eso |
| "Familiar" de número nuevo pidiendo dinero | 25 | La estafa más común en WhatsApp |
| Pedido de código/SMS/token | 25 | El código es la contraseña del momento |
| Falsa autoridad (central de seguridad, banco central) | 20 | El banco central no llama a clientes |
| Urgencia fabricada ("ahora", "no cuelgues") | 20 | La estafa necesita prisa |
| Pedido de secreto | 18 | El secreto impide verificar |
| Amenaza de bloqueo/pérdida | 15 | Una amenaza es presión, no procedimiento |
| Premio con tarifa para liberar | 15 | Un premio real nunca cobra |
| Seña antes de visitar el inmueble | 15 | Firma del falso alquiler |
| Enlace, sobre todo acortado | 12 | El banco no resuelve cuentas por enlace |

Bandas: **0–24** pocas señales · **25–54** atención · **55–100** muchas señales de estafa. La puntuación suma los pesos de las señales presentes y se limita a 100.

## 4. Accesibilidad como requisito, no adorno

Letra grande, frases cortas, botones grandes, contraste fuerte, nada de jerga sin explicación. El público que más intentos de estafa sufre es el que menos tolera interfaces complicadas: **si la abuela no puede usarlo, el proyecto fracasó** — aunque el código sea correcto.

## 5. Límites honestos

- **No recupera dinero.** Un Pix autorizado por la víctima es el caso más difícil del MED; este proyecto no promete devolución a nadie.
- **No habla con bancos.** No hay integración con institución alguna; la impugnación la hace la persona, en la app de su propio banco.
- **No sustituye al MED ni a la policía.** La tarjeta de acción orienta los primeros pasos; la denuncia policial y los canales oficiales siguen siendo los caminos formales.
- **El verificador se equivoca en ambos sentidos.** Un mensaje sin las señales conocidas puede ser una estafa nueva; un mensaje con señales puede ser legítimo y mal escrito. Por eso habla de **señales**, nunca de veredictos.
- **La educación tiene techo.** Entrenar reduce la chance de caer; no la anula. La defensa completa exigiría cambios de bancos y plataformas fuera del alcance de este proyecto — y el texto lo dice en vez de fingir lo contrario.

## 6. Fuentes

- FBSP/Datafolha (2025): 24 millones de víctimas en 12 meses, ~R$ 29 mil millones de pérdidas.
- Febraban (2025): el 44% de las personas mayores ya sufrió un intento de estafa.
- Banco Central de Brasil: estadísticas Pix/MED de 2025 (R$ 696 millones devueltos de R$ 7.770 millones en fraudes confirmados), compiladas en 2026.
- Resolución BCB nº 1/2020 (Reglamento del Pix, MED, art. 41-B): impugnación en hasta 80 días desde la transacción.
- Resolución BCB nº 493/2025 (MED 2.0): rastreo más allá de la primera cuenta receptora, obligatorio desde el 2 de febrero de 2026.

---

# Parte II — Manifiesto

El manifiesto completo está en `MANIFESTO.es.md`, en la raíz del repositorio, y al final de esta página.
