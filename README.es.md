<p align="center"><img src="assets/demo.gif" alt="ARA 1194 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1194 logo" width="120"></p>

# ARA 1194 — Plan de Relaciones Saludables

**Pasos pequeños y amables en un horizonte de atardecer — progreso ponderado y el siguiente movimiento recomendado, solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1194/actions/workflows/ci.yml/badge.svg)

> **Planificador educativo: no sustituye la terapia ni a un profesional.** Ante violencia, abuso o riesgo, busca ayuda profesional y servicios locales de emergencia.

## Qué hace

ARA 1194 convierte intenciones de relación en un plan de acciones: cada paso tiene área (comunicación, confianza, tiempo de calidad, límites, reparación, gratitud), prioridad 1–5, esfuerzo 1–5, plazo y completado. El núcleo calcula el progreso ponderado por prioridad, pasos atrasados, pasos que vencen en 7 días, progreso por área y el siguiente paso recomendado — puntuado por `prioridad × 10 / esfuerzo + urgencia`, donde la urgencia crece a medida que se acerca el plazo (y sigue creciendo con el atraso).

- Panel oscuro coral de atardecer: el sol sube con tu progreso ponderado; marca pasos para recalcular localmente
- Gráfico de progreso por área generado por el propio código
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión (fecha de referencia 2026-12-17)

## Interfaz

![ARA 1194](assets/print.png)

## Gráfico generado por el propio código

![gráfico](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. (Python 3, solo biblioteca estándar)

```bash
./bin/ara1194 demo
./bin/ara1194 demo --lang es
./bin/ara1194 plano exemplo/passos.json
./bin/ara1194 grafico assets/grafico.svg
./bin/ara1194 serve   # http://127.0.0.1:11940
make check
```

## Demo determinista

```text
ARA 1194 — Healthy Relationships Plan (demo, 2026-12-17)
- [x] Weekly check-in conversation         communication P5 E2 due 2026-12-14
- [x] Agree a phone-free dinner            quality_time  P4 E1 due 2026-12-15
- [ ] Apologize and repair the missed plan repair        P5 E2 due 2026-12-16 OVERDUE
- [ ] Share the weekly calendar            trust         P3 E2 due 2026-12-18
- [ ] Set a boundary on work messages      boundaries    P4 E2 due 2026-12-20
- [ ] Write a short gratitude note         gratitude     P2 E1 due 2026-12-19
- [ ] Plan a weekend walk together         quality_time  P3 E2 due 2026-12-27
- [ ] Review the shared budget calmly      trust         P4 E4 due 2026-12-10 OVERDUE
- [x] Listen without interrupting exercise communication P5 E2 due 2026-12-22
Weighted progress 40.0% · done 3/9 · overdue 2 · next: Apologize and repair the missed plan
```

## Ejemplo de entrada

Ver [`exemplo/passos.json`](exemplo/passos.json) — datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente sin conexión. Cada paso: `title`, `area`, `priority` (1–5), `effort` (1–5), `due` (AAAA-MM-DD), `done`.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1194","porta":11940}` |
| GET | `/api/demo` | análisis del plan demo determinista |
| POST | `/api/plano` | analiza `{"steps":[...]}` (`reference_date` opcional) |

## Pruebas

```bash
make test
make check   # pruebas + diff del gráfico byte a byte + demo + ejemplo
```

## Privacidad

Funciona solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Este es un **planificador educativo de acciones** con datos ficticios en la demo; la puntuación de recomendación es una heurística simple y transparente, no orientación clínica. **No** sustituye la terapia ni a un profesional: ante violencia, abuso o riesgo, busca ayuda profesional y servicios locales de emergencia.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).
