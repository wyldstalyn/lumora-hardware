# Lumora engineering spec for RFQ (rev A, 2026-12-02)

Dimensions come from `cad/src/generate_stl.py` (concept CAD) and the parts list from `docs/concept-dossier.html`. All dimensions
are in mm. **These are concept dimensions for quoting. The supplier's DFM will change them.** Items marked **TBD** are
decided after works-like prototype testing.

## 1. Core (sealed UV-C module)

### 1.1 Envelope
| Feature | Value | Source |
|---|---|---|
| Outer diameter | Ø44.0 | `CORE_D` |
| Height | 16.0 | `CORE_H` |
| Edge fillet, top and bottom | R3.0 | `core()` |
| Window recess, each face | Ø22.0 × 0.8 deep | `win_r = 11`, `rec = 0.8` |
| Mass target | ≤ 45 g (TBD) | estimate |
| Fit in docks | 0.3 radial clearance to collar pocket and cage seat (Ø44.6) | `CLEAR` |

### 1.2 Construction
| Part | Spec |
|---|---|
| Shell | 316 / 316L stainless, two deep-drawn halves, passivated, food-contact finish (Ra ≤ 0.8 µm outside). **See open issue 1 (RF and Qi path).** |
| Windows | 2 × JGS1 fused silica disc, about Ø20–22 × 1.0, both sides polished. Transmission ≥ 85% at 275 nm (supplier curve required). Edge chamfer 0.2 × 45°. |
| Window seal | UV-C-stable silicone or a compression gasket. **Not** a standard UV-cure adhesive (yellows under 275 nm). Supplier to propose and test. |
| Shell seal | Option A: fiber-laser seam weld. Option B: polymer carrier + compressed silicone gasket. Supplier to recommend (see `sim/` seal toggle). |
| Internal | Main PCB (MCU, driver, charger, sensors) + one LED board per face (or a rigid-flex), Li-ion cell, Qi Rx coil + ferrite. |

### 1.3 Electrical and functional
| Function | Requirement |
|---|---|
| UV-C emitters | 2 per face (4 total). Peak 270–280 nm (275 ± 5 nm). 3535 SMD package preferred. Optical power per face **TBD from dose test: design range 10–80 mW**. LED brand and part number must be named in the quote. |
| LED driver | Constant-current, programmable. Open/short detection per string. Thermal derating. |
| Run time per cycle | 60–180 s (firmware), duty-limited so the case stays ≤ 45 °C. |
| Cycle verification | UV-C photodiode (SiC or AlGaN) per face, or one shared. Calibrated against a reference meter at end of line (see QA). |
| Interlocks (eye safety) | LEDs fire only if (a) the hall sensor sees the collar magnet **and** the IMU shows the face toward the bottle, or (b) water is detected on the active face. Otherwise hard off. Must be fail-safe in hardware, with a watchdog. |
| Water sensing | Method **TBD** (capacitive through a non-metal face, or two isolated electrodes). See open issue 2. |
| MCU / radio | Nordic nRF52-class BLE 5.x (nRF52805 / 52810 / 52832, or an equivalent the supplier proposes). Pre-certified module preferred. Antenna must radiate out of the finished enclosure. |
| Battery | Li-ion / LiPo with protection circuit, ~400 mAh (300–500 OK), cell UN38.3 and IEC 62133-2 reports required. Round or custom shape welcome. |
| Charging | Qi receiver (BPP, 5 W class or lower) through the shell. Charge 0–45 °C, with NTC. No exposed contacts or port. |
| Battery life target | ≥ 2 weeks at 6 cycles/day (TBD with LED choice). |
| Ingress | IP68: 1.5 m, 30 min type test. Per-unit pressure-decay or helium leak test on the line. Dishwasher-safe target (top rack, 70 °C), TBD. |
| Durability | 1.2 m drop onto hard floor (6 faces, 26 drops) with no leak and no function loss. Thermal cycle −20 / +60 °C, 50 cycles. |
| Marking | Laser-marked serial and date code. UV-C warning symbol per IEC 62471 risk group outcome. |

### 1.4 Open issues the supplier should comment on
1. **RF and Qi through metal.** A closed stainless shell blocks Bluetooth and Qi. We expect one face, or part of it, to be non-metallic
   (glass, zirconia or PPSU/PC). Another option is a polymer shell with a stainless trim ring. **We want your recommendation and its cost.**
2. **Water sensing** method compatible with the sealing choice.
3. **Laser weld heat** near the Li-ion cell: fixture and thermal study.
4. **LED choice vs dose:** we'll share dose data from works-like units. Please quote two LED tiers if you can.

## 2. 63-400 lid collar

| Feature | Value | Source |
|---|---|---|
| Neck finish | 63-400 (Ø63 thread OD, 6 TPI = 4.233 pitch, ~1.4 turns) | `collar_63_400()` |
| Skirt bore | Ø64.2 (thread OD + 0.6 radial) | `bore_r` |
| Outside diameter | Ø72.0 + 36 grip ribs (1.2 × 1.4) | `outer_r`, knurl |
| Skirt height | 16.0 | `skirt_h` |
| Floor thickness | 2.4 | `floor_t` |
| Core pocket | Ø44.6 × 15.0 deep (Core sits 1.0 proud). 1.0 lead-in chamfer. | `pocket_r`, `pocket_h` |
| UV aperture | Ø24.0 through the floor | `ap_r` |
| Overall height | 33.4 | computed |
| Internal thread | Ridge depth 1.5, width 2.2, starts 3.0 above skirt bottom | `helix_ridge` |
| Magnet pocket | 6 × 2 disc magnet, in the pocket floor (N52 or N42, Ni-Cu-Ni or epoxy-coated) | docstring |
| Gasket | Food-grade silicone neck gasket on the floor underside between the bore and the aperture | docstring |
| Material | UV-stabilized PP (or PPSU / Tritan, supplier to suggest). Food-contact compliant (FDA 21 CFR 177.1520 for PP, LFGB). | dossier |
| Mold | 4-cavity suggested. **Internal thread → unscrewing or collapsible core.** Please quote both cavitations if they differ. |
| UV exposure | The aperture rim and pocket floor see 275 nm directly. Material must survive 1,000 h equivalent without cracking (TBD test). |

## 3. Drop-in cage

| Feature | Value | Source |
|---|---|---|
| Base | Ø52.0 × 4.0 | `base_r`, `base_h` |
| Core seat | Ø44.6, recessed 1.0 | `seat_r` |
| Ribs | 6 × (2.6 × 4.0), height 17.0, on Ø44.6 + 1.3 | `drop_cage()` |
| Retaining lip | Ring from Ø41.4 to Ø52.0 × 2.0 thick, at z = 19.8 | `lip_z` |
| Overall height | ~21.8 | computed |
| Weight insert | Stainless (304 or 316) disc, Ø30 × 4, pressed into the base pocket | docstring |
| Material | Same resin family as the collar. Food-contact. UV-C stable. | |
| Fit note | The Core snaps past the lip. Measure the target bottle mouth inner diameters (Ø52 cage OD) before tooling. | |

## 4. Optional charging dock

| Feature | Value | Source |
|---|---|---|
| Body | Ø80.0 × 8.0, R2.0 edge fillets | `charging_pad()` |
| Locating recess | Ø45.6 × 1.6 deep | `rec_r`, `rec_d` |
| Input | USB-C boss, 8 × 10 × 3, at the rim | `box(...)` |
| Electronics | Qi BPP transmitter (5 W), FOD, status LED. FCC Part 18 or 15 as applicable. Off-the-shelf Qi Tx module acceptable. | |
| Material | PC/ABS, matte, non-slip base pad | |

## 5. Packaging
Starter Kit retail box (printed folding carton, molded-pulp insert) holding the Core, collar and cage, with a quick-start card
carrying the UV-C safety notice. Case pack 24. Packed for ISTA 3A. Li-ion shipping marks per UN3481 (contained in equipment).

## 6. Software and firmware
We supply firmware (open source). The supplier provides programming and test fixtures, flashes the production image, and logs
serial number ↔ MAC ↔ UV calibration constant ↔ test results per unit (CSV or MES export delivered with each lot).
