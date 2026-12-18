# ara1914 · Herb Garden Kitchen Planner

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Hierbas de cocina: siembra, cosecha y conservación, maceta a maceta.**

## Qué hace

Planifica germinación y cosecha, riego, espaciado, ajuste al sol y conservación para albahaca, perejil, cilantro, menta, romero y tomillo en macetas de cocina, según el mes de siembra y el sol diario.

## Demo (determinista, sin conexión)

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

![Captura de la interfaz](assets/print.png)

Gráfico generado por la propia herramienta (`./bin/ara1914 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```bash
./bin/ara1914 serve        # http://127.0.0.1:19140
./bin/ara1914 --version
make check
```

Luego abre la dirección impresa (solo 127.0.0.1). La interfaz es trilingüe: inglés por defecto, con selector PT/ES y preferencia guardada.

## API local

| Endpoint | Description |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1914","porta":19140}` |
| `GET /api/demo` | deterministic demo result |
| `POST /api/herbs` | main calculation, JSON body like `exemplo/herbs.json` |

Todos los endpoints son JSON local; nada sale de tu máquina.

## Pruebas

```bash
make check
```

Las pruebas cubren los cálculos del núcleo, validación, determinismo del gráfico, la página trilingüe (mismas claves i18n en EN/PT/ES) y los tres README.

## Privacidad

Local-first: escucha solo en 127.0.0.1, cero dependencias, sin CDN, sin telemetría, sin red externa.

## Límites honestos

Guía de ventana para condiciones caseras típicas: clima, cultivar y luz interior varían; observa tus plantas. Lava las hierbas cosechadas y verifica la identificación antes de comer cualquier planta. No es consejo agrícola ni médico.

## Licencia

MIT © 2026 allyxzs. Parte de la familia ARA (19xx — Comida, Sabor y Orígenes).
