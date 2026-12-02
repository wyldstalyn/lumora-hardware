# Lumora

**Clean light for the bottle you love.** Lumora Core is a sealed UV‑C puck that clicks into a
lid made for your bottle, or drops straight in. This repository holds the concept design files,
brand kit, marketing creative and the landing page.

> Status: **concept / looks-like stage.** Nothing here is a tested product. Dimensions, prices,
> battery life and performance are design targets.

## What's here

| Folder | Contents |
|---|---|
| [`cad/stl`](cad/stl) | Concept 3D models, ready to view or 3D‑print: Core, 63‑400 lid collar, drop‑in cage, charging dock, lid assembly |
| [`cad/src/generate_stl.py`](cad/src/generate_stl.py) | Parametric generator for every STL (Python 3, no dependencies). Change a dimension, run it, get new models. |
| [`brand`](brand) | Logo and mark (SVG), brand guide: color, type, voice |
| [`brand/creative`](brand/creative) | Marketing plan, 120 s and 30 s infomercial scripts, social lines |
| [`site`](site) | Landing page with 3D viewer and waitlist (static, GitHub Pages ready) |
| [`suppliers`](suppliers) | Supplier shortlist for prototype samples and the sample-request email |
| [`docs`](docs) | Concept dossier: LARQ breakdown, Core design, economics, risks |
| [`sim`](sim) | **Factory simulator**: the planned production line with stations, yields, bottleneck, WIP and cost per kit, all as editable estimates ([open it](https://claude.ai/artifact/HWQTQ4vTWenqVxQDyghSva)) |

## Parts (mm)

| Part | Size | Notes |
|---|---|---|
| Core | Ø44 × 16 | 316 stainless shell, quartz window each face, IP68 target |
| Lid collar 63‑400 | Ø74 × 33 | Fits a 63‑400 neck finish (e.g. Nalgene wide mouth). Other brands need measured thread data. |
| Drop‑in cage | Ø52 × 22 | Holds the Core face‑up; takes a stainless weight insert |
| Charging dock | Ø80 × 8 | Optional; the Core charges on any Qi pad |

Regenerate the models:

```bash
python3 cad/src/generate_stl.py cad/stl
```

## Landing page

`site/index.html` is self-contained. To host it on GitHub Pages, publish the `site` folder and set
`WAITLIST_ENDPOINT` at the top of the page script to a form service (Formspree, ConvertKit, etc.) so
sign-ups are collected. Set `REPO_URL` to link this repository from the page.

## Rights

© 2026 Lumora. All rights reserved. Brand names of third-party bottles are used only to describe
fit; Lumora is not affiliated with those brands.
