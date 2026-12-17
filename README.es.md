<p align="center"><img src="assets/demo.gif" alt="Demo de ARA 1134" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo de ARA 1134" width="120"></p>

# ARA 1134 — Plan de Postura

**Una rampa gradual azul y verde para postura y movilidad — pasos pequeños, semana a semana, solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1134/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1134 · Plano de Postura crea un plan gradual de postura/movilidad semana a semana a partir de tus minutos actuales por sesión, una meta, el número de semanas, sesiones por semana, un enfoque (cuello, espalda, cadera o general), tu nivel de dolor (0–10) y alguna señal de alerta (entumecimiento, hormigueo o debilidad).

- Progresión con tope: como máximo **+10% por semana**, nunca más allá de la meta
- El dolor moderado (4–6) hace la rampa más lenta: **+5% por semana**
- Dolor alto (≥7) o señal de alerta significa **ninguna progresión** — el plan se mantiene y recomienda consultar a un profesional de salud antes de avanzar
- Cada semana muestra minutos por sesión, total semanal y una rotación de tres ejercicios suaves para el enfoque
- Rampa interactiva azul→verde de escalones semanales clicables, números grandes, píldoras, tarjetas de cristal
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión

## Interfaz

![ARA 1134](assets/print.png)

## Gráfico generado por el propio código

![gráfico](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Python 3, solo biblioteca estándar.

```bash
./bin/ara1134 demo                 # usa --lang pt o --lang es
./bin/ara1134 plan exemplo/plano.json
./bin/ara1134 grafico assets/grafico.svg
./bin/ara1134 serve                # http://127.0.0.1:11340
make check
```

## Demo determinista

```text
ARA 1134 — Plan de Postura (demo, 2026-12-17)
- Semana 1: 10 min/sesión x4 = 40 min/semana  [cat_cow, bird_dog, glute_bridge]
- Semana 2: 11 min/sesión x4 = 44 min/semana  [bird_dog, glute_bridge, thoracic_rotation]
- Semana 3: 12.1 min/sesión x4 = 48.4 min/semana  [glute_bridge, thoracic_rotation, cat_cow]
- Semana 8: 18 min/sesión x4 = 72 min/semana  [thoracic_rotation, cat_cow, bird_dog]
estado: progress · aumento máx./semana: 10% · total 451.2 min
Detente si duele. No es prescripción; no sustituye a un profesional de salud.
```

## Ejemplo de entrada

Mira [`exemplo/plano.json`](exemplo/plano.json) — datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente sin conexión:

```json
{"current_minutes": 10, "goal_minutes": 18, "weeks": 8, "sessions_per_week": 4,
 "focus": "back", "pain_level": 3, "warning_sign": false}
```

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1134","porta":11340}` |
| GET | `/api/demo` | plan demo determinista |
| POST | `/api/plan` | crea un plan a partir del JSON anterior |

## Pruebas

```bash
make test
make check   # pruebas + diff byte a byte del gráfico + demo + ejemplo
```

## Privacidad

Funciona solo en `127.0.0.1:11340`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Esto es una ayuda gradual de planificación, **no es una prescripción** y **no sustituye a un profesional de salud**. La rotación de ejercicios es genérica y suave por diseño; no está hecha para ningún diagnóstico. Con dolor persistente o intenso, entumecimiento, hormigueo o debilidad, busca atención profesional antes de progresar — y detén cualquier ejercicio que duela.

## Licencia

MIT © 2026 allyxzs. Mira [LICENSE](LICENSE).
