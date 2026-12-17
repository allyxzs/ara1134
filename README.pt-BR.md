<p align="center"><img src="assets/demo.gif" alt="Demo do ARA 1134" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo do ARA 1134" width="120"></p>

# ARA 1134 — Plano de Postura

**Uma rampa gradual azul e verde para postura e mobilidade — passos pequenos, semana a semana, só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1134/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1134 · Plano de Postura monta um plano gradual de postura/mobilidade semana a semana a partir dos seus minutos atuais por sessão, uma meta, o número de semanas, sessões por semana, um foco (pescoço, costas, quadril ou geral), seu nível de dor (0–10) e algum sinal de alerta (dormência, formigamento ou fraqueza).

- Progressão com teto: no máximo **+10% por semana**, nunca além da meta
- Dor moderada (4–6) deixa a rampa mais lenta: **+5% por semana**
- Dor alta (≥7) ou sinal de alerta significa **nenhuma progressão** — o plano fica parado e recomenda procurar um profissional de saúde antes de avançar
- Cada semana mostra minutos por sessão, total semanal e uma rotação de três exercícios suaves para o foco
- Rampa interativa azul→verde de degraus semanais clicáveis, números grandes, pílulas, cartões de vidro
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline

## Interface

![ARA 1134](assets/print.png)

## Gráfico gerado pelo próprio código

![gráfico](assets/grafico.svg)

## Como rodar

Sem dependências externas. Python 3, só biblioteca padrão.

```bash
./bin/ara1134 demo                 # use --lang pt ou --lang es
./bin/ara1134 plan exemplo/plano.json
./bin/ara1134 grafico assets/grafico.svg
./bin/ara1134 serve                # http://127.0.0.1:11340
make check
```

## Demo determinística

```text
ARA 1134 — Plano de Postura (demo, 2026-12-17)
- Semana 1: 10 min/sessão x4 = 40 min/semana  [cat_cow, bird_dog, glute_bridge]
- Semana 2: 11 min/sessão x4 = 44 min/semana  [bird_dog, glute_bridge, thoracic_rotation]
- Semana 3: 12.1 min/sessão x4 = 48.4 min/semana  [glute_bridge, thoracic_rotation, cat_cow]
- Semana 8: 18 min/sessão x4 = 72 min/semana  [thoracic_rotation, cat_cow, bird_dog]
estado: progress · aumento máx./semana: 10% · total 451.2 min
Pare se doer. Não é prescrição; não substitui profissional de saúde.
```

## Exemplo de entrada

Veja [`exemplo/plano.json`](exemplo/plano.json) — dados fictícios e fixos (data de referência 2026-12-17), totalmente offline:

```json
{"current_minutes": 10, "goal_minutes": 18, "weeks": 8, "sessions_per_week": 4,
 "focus": "back", "pain_level": 3, "warning_sign": false}
```

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1134","porta":11340}` |
| GET | `/api/demo` | plano demo determinístico |
| POST | `/api/plan` | monta um plano a partir do JSON acima |

## Testes

```bash
make test
make check   # testes + diff byte a byte do gráfico + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1:11340`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Isto é um apoio gradual de planejamento, **não é prescrição** e **não substitui um profissional de saúde**. A rotação de exercícios é genérica e suave por desenho; não é feita para nenhum diagnóstico. Com dor persistente ou intensa, dormência, formigamento ou fraqueza, procure atendimento profissional antes de progredir — e pare qualquer exercício que doer.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
