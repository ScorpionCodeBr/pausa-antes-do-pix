# Pausa Antes do Pix (Pausa Antes del Pix)

**Entrena reconocer la estafa antes de que llegue — y sabe qué hacer en los primeros minutos si ya llegó.**

Brasil contó **24 millones de víctimas** de estafas financieras en 12 meses (FBSP/Datafolha, 2025), ~R$ 29 mil millones de pérdidas, y el MED devolvió solo R$ 696 millones de los R$ 7.770 millones confirmados como fraude en Pix en 2025 (Banco Central). Recuperar es la excepción. **La pausa es la defensa.**

> Las ideas, la arquitectura y los métodos aquí publicados son abiertos: **cualquier país, gobierno, órgano público o regulador, institución o empresa puede aplicarlos e implementarlos — en todo o en parte, en lo que corresponda a su competencia y a su ordenamiento jurídico — adaptándolos a su realidad, sin necesidad de autorización.**

## Qué hay aquí

1. **Simulador de estafas** — historias ficticias ramificadas (falsa central de seguridad, familiar de número nuevo, factura cambiada, falso alquiler, familiar en apuros) para entrenar el reconocimiento de señales equivocándote sin perder nada. Corre en el navegador, en el sitio.
2. **Verificador de mensajes 100% local** — pega el mensaje sospechoso: puntúa las señales de estafa documentadas y explica cada una en lenguaje simple. **Nada sale de tu dispositivo.** Señala indicios; nunca da veredictos.
3. **Tarjeta de acción del MED** — los primeros pasos tras un Pix de estafa: impugnar ya en la app del banco, plazo de hasta 80 días, qué pruebas guardar, dónde reclamar si el banco niega.
4. **Tarjeta del MED para la nevera (PDF)** — la misma tarjeta en una página A4 para imprimir y pegar en la nevera, con campos para completar a mano (banco, teléfono de la tarjeta, protocolo): `assets/med-card-es.pdf`.
5. **Narración en audio** — botones grandes de "escuchar" leen los escenarios de entrenamiento y la tarjeta del MED en voz alta, en los tres idiomas, usando la voz que ya está en tu dispositivo: nada se graba, se envía ni se descarga.

Diseñado para quien más intentos sufre: **letra grande, frases cortas, botones grandes** — accesibilidad como requisito, no adorno.

## Correr el verificador (referencia en Python)

```bash
PYTHONPATH=src python -m pausa_pix check "central de segurança, urgente, faça um pix de segurança para a conta segura"
PYTHONPATH=src python -m pytest tests/ -q
```

## Límites honestos

No recupera dinero, no habla con bancos, no sustituye al MED ni a la policía. El verificador se equivoca en ambos sentidos — por eso habla de **señales**, nunca de veredictos. Detalles: `docs/design.es.md`.

## Documentos

- Diseño, evidencias y límites: `docs/design.es.md` · Português: `docs/design.pt-BR.md` · English: `docs/design.md`
- Manifiesto: `MANIFESTO.es.md`
- Hoja de ruta: `docs/ROADMAP.md`

## Licencia

AGPLv3. Sitio generado por `tools/build_site.py`.
