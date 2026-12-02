# Third-party code in the factory simulator

`sim/index.html` is one self-contained page. It loads one library at run time and adapts code from one other open-source project. Nothing else is bundled, and no model, texture or HDRI files are downloaded: every machine is generated from code.

| Project | Version | License | How it is used |
|---|---|---|---|
| [three.js](https://github.com/mrdoob/three.js) | 0.185.1 (pinned) | MIT, © 2010–2026 three.js authors | WebGL renderer for the 3D factory. It loads on demand from jsDelivr as ES modules: `three@0.185.1/+esm`, plus the addons `RoundedBoxGeometry`, `GTAOShader` and `postprocessing/Pass` (`FullScreenQuad`). Every addon imports the same pinned build URL, so there is a single copy of three. If the download fails, the page falls back to the 2D floor plan. |
| [airsup-lab](https://github.com/AirsupHQ/airsup-lab) ("The lab") | commit `e21864b` | MIT, © 2026 The lab authors | Rendering techniques adapted into the `F3D` module (see below) and the machine states in the discrete-event run. |

## What was adapted from airsup-lab

The code was ported from TypeScript to plain JavaScript and adjusted for a 59 × 37 m factory instead of a lab bench. It lives in the `F3D` module and the `LineSim` class of `index.html`.

| airsup-lab file | Used for |
|---|---|
| `src/scene/room.ts`, `studioEnvironment()` | PMREM image-based lighting from a gradient dome and softbox panels. The panels are re-laid as high-bay light rows. |
| `src/core/materials.ts`, `surf()` | `onBeforeCompile` surface detail: colour and roughness breakup from 3D noise, micro bump, and specular anti-aliasing. Cut planes, layer lines, ribs, tint and streaks were left out. |
| `src/core/noise.ts`, `makeNoise3D()` and the GLSL helpers | The tileable 3D value-noise texture that drives the surface detail. |
| `src/render/pipeline.ts`, `Pipeline` | High quality mode: MSAA HDR scene target, GTAO with depth-aware blur, a bloom down/up chain, and a final ACES fit with grade, vignette and grain. The background is matched to the page colour. Plume, heat haze, depth of field and chromatic aberration were left out. |
| `src/line/line.ts`, `arm()` / `ik()` | The 2-link analytic-IK robots: the take-out robot on each injection press and the palletizer at kitting. Also the status towers, glow materials and scrolling belt texture. |
| `src/ui/labels.ts`, `Labels` | Screen-space HTML label pills with smoothed fade and vertical overlap relaxation. |
| `src/line/sim.ts` | The machine state model (idle, work, blocked, down) and the failure/repair events used by `LineSim`. |

airsup-lab's NOTICE says it is not affiliated with, endorsed by or sponsored by any company whose products it depicts. The same applies here: Lumora has no relationship with Airsup.

### airsup-lab license

```
MIT License

Copyright (c) 2026 The lab authors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

three.js is used unmodified from the CDN under its MIT license: https://github.com/mrdoob/three.js/blob/r185/LICENSE

## Considered and not used

- **External glTF models, HDRIs and textures** (Kenney, Poly Haven, Khronos samples). The CC0 kits have no SMT lines, reflow ovens, injection presses or UV-C test gear, and the artifact page has to stay small and load from allowed CDNs only. airsup-lab gets its look from code-generated models with procedural materials, so the simulator does the same.
- **URDF robot models.** A two-link analytic IK arm is enough to show a take-out robot and a palletizer, and needs no model files.
- **SimPy.** It is Python. The discrete-event engine here is a small JavaScript event heap built the same way (resources, timeouts, failure and repair processes).
- **three.js VRButton / ARButton.** The page already starts WebXR sessions itself and explains when the frame blocks them, which these buttons do not do.
