# ara1914 · Herb Garden Kitchen Planner

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Ervas de cozinha: plantio, colheita e conservação, vaso a vaso.**

## O que faz

Planeja germinação e colheita, rega, espaçamento, adequação ao sol e conservação para manjericão, salsa, coentro, hortelã, alecrim e tomilho em vasos de cozinha, a partir do mês de semeadura e do sol diário.

## Demo (determinística, offline)

```bash
./bin/ara1914 demo
./bin/ara1914 herbs exemplo/herbs.json
```

```json
{
  "herb": "basil",
  "pots": 4,
  "germination_days": 7,
  "days_to_harvest": 35,
  "harvest_month": 11,
  "water_ml_week": 2800,
  "spacing_cm": 25,
  "sun_verdict": "ideal",
  "preservation": "freeze in oil cubes or pesto",
  "warnings": []
}
```

![Print da interface](assets/print.png)

Gráfico gerado pela própria ferramenta (`./bin/ara1914 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1914 serve        # http://127.0.0.1:19140
./bin/ara1914 --version
make check
```

Depois abra o endereço impresso (só 127.0.0.1). A interface é trilíngue: inglês padrão, com seletor PT/ES e preferência salva.

## API local

| Endpoint | Description |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1914","porta":19140}` |
| `GET /api/demo` | deterministic demo result |
| `POST /api/herbs` | main calculation, JSON body like `exemplo/herbs.json` |

Todos os endpoints são JSON local; nada sai da sua máquina.

## Testes

```bash
make check
```

Os testes cobrem os cálculos do núcleo, validação, determinismo do gráfico, a página trilíngue (mesmas chaves i18n em EN/PT/ES) e os três READMEs.

## Privacidade

Local-first: escuta só em 127.0.0.1, zero dependências, sem CDN, sem telemetria, sem rede externa.

## Limites honestos

Orientação de janela para condições domésticas típicas: clima, cultivar e luz interna variam, observe suas plantas. Lave as ervas colhidas e confira a identificação antes de comer qualquer planta. Não é orientação agrícola nem médica.

## Licença

MIT © 2026 allyxzs. Parte da família ARA (19xx — Comida, Sabor & Origens).
