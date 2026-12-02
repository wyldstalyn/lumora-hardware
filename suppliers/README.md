# Lumora — supplier shortlist for samples (Dec 2026)

Goal: a **works-like prototype** in 6–10 weeks, built from off-the-shelf parts, then
a **factory sample** of a full UV-C cap from an experienced Shenzhen ODM to compare against.
Nothing here has been contacted yet. Verify each supplier before paying for anything
(business licence, video call of the factory, references, Alibaba Trade Assurance or escrow).

## Track A — build our own prototype (buy from distributors)

| Part | Candidates | Why | Where |
|---|---|---|---|
| UV-C LEDs, 270–280 nm | ams OSRAM OSLON UV 3535 (≈40–60 mW), Würth Elektronik WL-SUMW (3–50 mW), Vishay VLMU35 (≈13.5 mW), Stanley Electric LEU (≈2.5 mW), Seoul Viosys (via LEDSupply star boards) | Range of power levels to test dose vs battery life. Start with 2 × 20–40 mW per face. | RS, Newark, Mouser, Digi-Key, LEDSupply |
| Newer high-power UV-C | Violumas (Fremont, CA) — 265/275 nm SMD and COB, released Feb 2026 | US supplier, worth a sample request for efficiency comparison | Direct |
| UV-transparent windows | JGS1 fused silica discs, Ø20–24 × 1 mm | Must pass 270–280 nm. Ask for the transmission curve. | UniversityWafer (small qty, diced), Knight Optical, Edmund Optics (UV fused silica), Alibaba sellers for cheap test pieces |
| MCU + Bluetooth | Nordic nRF52 series dev kit or a small nRF52 module | Low power, app-ready | Digi-Key / Mouser |
| Wireless charging + Li-ion charger | TI BQ51050B-class Qi receiver/charger evaluation board + small Würth or TDK receiver coil | Lets the Core stay fully sealed | Digi-Key / Mouser |
| Battery | 300–500 mAh Li-ion pouch cell with protection circuit (e.g. 402030 / 502030 size) | Fits a Ø44 × 16 mm puck | Adafruit / SparkFun for prototypes; Grepow or EEMB for production quotes |
| Sensors | UV-C photodiode (SiC or GaN type), hall sensor, 6-axis IMU | Cycle check, lid interlock, orientation | Digi-Key / Mouser |
| Housings | SLA resin prints of the lid, cage and Core shell from `/cad/stl` | Fit check on real bottles in days | Local print shop, JLCPCB/PCBWay 3D printing |
| PCB | Small round 2-layer boards, assembled | Cheap fast turns | JLCPCB, PCBWay |

**First-order shopping list (est. under $600):** 10 LEDs each of 3 models, 10 JGS1 windows, 2 nRF52 dev kits,
2 Qi receiver eval boards + 2 coils, 5 small Li-ion cells, 2 UV-C photodiodes, a cheap Qi pad,
SLA prints of every STL, and one of each target bottle.

## Track B — factory samples from UV-C bottle makers (Shenzhen ODMs)

Ask for their existing UV-C cap as a reference sample, and a quote to put their electronics in our Core shape.

| Supplier | What they list | Notes |
|---|---|---|
| Shenzhen NiceUV Optics Co. | UV-C bottle (SY01-04p), OEM/ODM, large facility | Listing dates from 2023: confirm it's current |
| Shenzhen Wang-Tech Co. | UV self-cleaning bottles, OEM/ODM team, Shenzhen + Dongguan | Found via a third-party directory, verify directly |
| Other UV-C bottle cap makers | Search Global Sources, HKTDC Sourcing, Made-in-China, Alibaba for "UVC bottle cap OEM" | Shortlist 3–5, request samples from at least 3 |

**Questions for every factory:** UV-C LED brand and part number; measured output and dose at
the bottle bottom; UV leakage test; battery cell brand and UN38.3 report; IP rating test;
food-contact material certificates (FDA / LFGB); NSF/ANSI 55 experience; MOQ and unit price at
1k / 5k / 10k; tooling cost; sample cost and lead time.

## Track C — testing labs (quote early)

| Lab | Relevance |
|---|---|
| EMSL Analytical | Has run E. coli log-reduction tests for UV-C bottle caps (CrazyCap) |
| Harrens Lab (Hayward, CA) | Ran LARQ's PureVis 2 E. coli efficacy report |
| NSF International | NSF/ANSI 55 certification route for UV water devices |
| A UL / Intertek / TÜV office | Photobiological safety (IEC 62471), battery, FCC for Bluetooth |

Ask for: E. coli and Staph log reduction **inside a real Stanley and Hydro Flask**, lid mode and drop-in mode, at 0, 1 and 3 minutes.

---

## Sample request email (template)

> **Subject:** Sample request: UV-C LED [part number] for a water-bottle product
>
> Hello [name],
>
> I'm developing Lumora, a sealed UV-C module that fits into and onto reusable water bottles.
> We're building prototypes now and evaluating [part / product] for it.
>
> Could you send [quantity] samples of [part number], along with the datasheet,
> [transmission curve / optical output at 275 nm / test reports]? We'd also like pricing at
> 1,000, 5,000 and 10,000 units per year and your typical lead time.
>
> Shipping address: [address]. Happy to pay for samples and shipping.
>
> Thank you,
> [Your name] · Lumora · [phone] · [email]

For factories (Track B), add: "Please also share your MOQ, tooling cost for a custom housing, and any
NSF/ANSI 55, UN38.3, FDA or LFGB reports for your existing UV-C caps."

## Sources
- Distributor listings for UV-C LEDs: RS Online (Würth, Vishay, ams OSRAM, Stanley Electric), LEDSupply (Seoul Viosys)
- Violumas launch: semiconductor-today.com, Feb 2026
- JGS1 windows: universitywafer.com, knightoptical.com, edmundoptics.com
- Factories: globalsources.com, china.org.ru directory, sourcing.hktdc.com
- Lab reports: LARQ PureVis 2 E. coli report (Harrens Lab), CrazyCap EMSL reports, CrazyCap NSF/ANSI 55 certificate
