<p align="center"><img src="assets/demo.gif" alt="ARA 1194 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1194 logo" width="120"></p>

# ARA 1194 — Plano de Relações Saudáveis

**Passos pequenos e gentis num horizonte de pôr do sol — progresso ponderado e o próximo movimento recomendado, só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1194/actions/workflows/ci.yml/badge.svg)

> **Planejador educacional: não substitui terapia nem profissional.** Em violência, abuso ou risco, procure ajuda profissional e serviços locais de emergência.

## O que faz

O ARA 1194 transforma intenções de relacionamento num plano de ações: cada passo tem área (comunicação, confiança, tempo de qualidade, limites, reparação, gratidão), prioridade 1–5, esforço 1–5, prazo e concluído. O núcleo calcula progresso ponderado por prioridade, passos atrasados, passos que vencem em 7 dias, progresso por área e o próximo passo recomendado — pontuado por `prioridade × 10 / esforço + urgência`, em que a urgência cresce conforme o prazo se aproxima (e continua crescendo no atraso).

- Dashboard escuro coral de pôr do sol: o sol sobe com o progresso ponderado; marque passos para recalcular localmente
- Gráfico de progresso por área gerado pelo próprio código
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline (data de referência 2026-12-17)

## Interface

![ARA 1194](assets/print.png)

## Gráfico gerado pelo próprio código

![gráfico](assets/grafico.svg)

## Como rodar

Sem dependências externas. (Python 3, só biblioteca padrão)

```bash
./bin/ara1194 demo
./bin/ara1194 demo --lang pt
./bin/ara1194 plano exemplo/passos.json
./bin/ara1194 grafico assets/grafico.svg
./bin/ara1194 serve   # http://127.0.0.1:11940
make check
```

## Demo determinística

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

## Exemplo de entrada

Veja [`exemplo/passos.json`](exemplo/passos.json) — dados fictícios e fixos (data de referência 2026-12-17), totalmente offline. Cada passo: `title`, `area`, `priority` (1–5), `effort` (1–5), `due` (AAAA-MM-DD), `done`.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1194","porta":11940}` |
| GET | `/api/demo` | análise do plano demo determinístico |
| POST | `/api/plano` | analisa `{"steps":[...]}` (`reference_date` opcional) |

## Testes

```bash
make test
make check   # testes + diff do gráfico byte a byte + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Este é um **planejador educacional de ações** com dados fictícios na demo; a pontuação de recomendação é uma heurística simples e transparente, não orientação clínica. Ele **não** substitui terapia nem profissional — em violência, abuso ou risco, procure ajuda profissional e serviços locais de emergência.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
