# Lumora Core: product brief for manufacturers (RFQ, Dec 2026)

**Lumora** (working name) is an open-source consumer hardware project, built in public: a sealed UV-C module that cleans the
reusable water bottle people already own. All CAD, docs and the cost model are public at
https://github.com/wyldstalyn/lumora-hardware.

**Where we are, plainly:** concept stage. No money has been raised or spent. No prototype has been tested. No supplier has been
chosen. We plan to pay for tooling and the first run through a **crowdfunded preorder campaign**. We're asking for quotes so the campaign
goal is based on real numbers.

## The product

| | |
|---|---|
| **Core** | Sealed puck, Ø44 × 16 mm. 2 × ~275 nm UV-C LEDs behind a JGS1 quartz window on **each** face. nRF52-class BLE MCU, LED driver, UV-C photodiode (verifies each cycle), hall-sensor lid interlock, water sensing, 6-axis IMU (picks the face pointing into water), ~400 mAh Li-ion cell, Qi receiver (no port). IP68 target. |
| **63-400 lid collar** | Injection-molded screw cap for 63-400 wide-mouth necks. The Core clicks into a pocket and treats the bottle through a Ø24 mm aperture. It has a magnet for the interlock. Later collars: Stanley, Owala, Hydro Flask, Yeti. |
| **Drop-in cage** | Weighted molded cage that holds the Core face-up at the bottom of any wide-mouth bottle. |
| **Dock (optional)** | Qi pad with a locating recess. Any Qi pad also works, so the dock isn't in the kit. |
| **Starter Kit** | Core + one collar + cage in a retail box. |

## Prices and volumes

- Retail: **$79** Starter Kit. **$59 for the first 2,000 founders.** About $10 shipping charged. Extra collar $15.
- **Founder run: ~2,000 kits** (about 2,100 with spares). Then **10,000 kits/month**, scaling to **50,000/month**.
- Planning cost target (our open simulator, not a quote): about **$26.50 landed per kit** at 10k/month. Our own review says this is
  optimistic (see `sim-review.md`). We want your real number.

## What we want from you

1. A quote for one or more of: Core electronics + final assembly, Core shell, collar and cage molding, test and pack-out, or the full
   turnkey kit.
2. Price at 2k / 10k / 50k per month. Tooling, NRE and fixtures listed separately, with tooling owned by us.
3. Your DFM feedback, especially on sealing, the RF/Qi path through the shell (see the spec's open issues), and LED choice.
4. Lead times from PO to first articles and to mass production.

## The package

- `engineering-spec.md`: dimensions, materials, electrical and functional requirements
- `bom-targets.csv`: parts with target prices
- `rfq-requirements.md`: volumes, testing and certification, quality, and the NDA-lite note
- `rfq-questions.md`: the questions every supplier should answer
- `quote-comparison.csv`: how we'll score quotes
- CAD: `/cad/stl/*.stl` and the generator `/cad/src/generate_stl.py`. These are concept models, not production CAD.

**Contact:** Lumora founder. Contact details are given in the email that sends this package.
