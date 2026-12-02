# Production line: stations, equipment, tooling and supplier considerations

> Generated from `line-stations.json` by `build_line_md.py`. Don't edit by hand. Interactive 3D version: `renders/line.html`.
> **Planning estimates.** No supplier has quoted. Cycle times and yields match `sim/index.html` where the station exists there;
> stations marked *new* come from `sim-review.md`. Plan basis: 22 days × 1 shift × 8 h, OEE 80%, max utilization 85%.

**Who owns what.** *CM* = the contract manufacturer's general equipment (in their hourly rate). *Lumora* = custom tooling, fixtures
and test rigs Lumora pays for and owns. They're held at the CM or supplier and listed in a tooling agreement, so they can move if the CM changes.

## Machines needed by volume

| # | Station | Cycle | Batch | First-pass yield | 2,000/mo | 10,000/mo | 50,000/mo |
|---|---|---|---|---|---|---|---|
| 1 | Incoming quality control (IQC) *(new)* | 4 s | 1 | 99.8% | 1 | 1 | 1 |
| 2 | PCB SMT assembly | 48 s | 8 | 98.5% | 1 | 1 | 1 |
| 3 | Automated optical inspection | 32 s | 8 | 99.0% | 1 | 1 | 1 |
| 4 | Depanel, flash firmware & functional test | 40 s | 4 | 98.0% | 1 | 1 | 2 |
| 5 | UV-C LED & photodiode placement | 30 s | 1 | 98.5% | 1 | 1 | 4 |
| 6 | Quartz window bonding — **design decision** | 180 s | 12 | 97.0% | 1 | 1 | 2 |
| 7 | Li-ion cell, Qi coil & ferrite install | 75 s | 1 | 98.5% | 1 | 2 | 10 |
| 8 | Non-metal RF/Qi face fit *(new)* — **open issue** | 20 s | 1 | 99.0% | 1 | 1 | 3 |
| 9 | Shell sealing: fiber laser seam weld — **design decision** | 30 s | 1 | 97.5% | 1 | 1 | 4 |
| 10 | IP68 leak test (pressure decay) | 60 s | 4 | 98.5% | 1 | 1 | 2 |
| 11 | UV output calibration | 36 s | 2 | 99.0% | 1 | 1 | 3 |
| 12 | Burn-in (charge + UV cycling) | 4 h | 240 | 99.5% | 1 | 2 | 8 |
| 13 | Final RF & Qi functional test *(new)* | 25 s | 4 | 99.0% | 1 | 1 | 1 |
| 14 | Final QA, laser mark & Core pack | 30 s | 1 | 99.7% | 1 | 1 | 4 |
| 15 | Injection molding: 63-400 collar | 32 s | 4 | 98.5% | 1 | 1 | 1 |
| 16 | Collar gasket & interlock magnet | 9 s | 1 | 99.5% | 1 | 1 | 2 |
| 17 | Injection molding: drop-in cage | 28 s | 4 | 99.0% | 1 | 1 | 1 |
| 18 | Stainless weight insert press | 6 s | 1 | 99.5% | 1 | 1 | 1 |
| 19 | Kitting, pack-out & pre-shipment AQL | 24 s | 1 | 99.8% | 1 | 1 | 3 |

## Totals by volume (estimates)

| | 2,000/mo | 10,000/mo | 50,000/mo |
|---|---|---|---|
| Lumora-owned tooling and fixtures | $127,500 | $133,000 | $313,000 |
| Lumora-owned test rigs and equipment | $270,000 | $279,000 | $916,000 |
| CM's own equipment (not paid by Lumora; in the hourly rate) | $650,000 | $658,000 | $908,500 |

The laser welder is counted as Lumora-owned ("CM or Lumora") because few consumer CMs own one. Shell deep-draw dies (~$22k) sit at the shell supplier and aren't in this table.

## Upstream parts (feed the line)

| Part | Feeds | Lead time | Consider |
|---|---|---|---|
| Bare PCBs (main + 2 LED face boards) | SMT | 2–3 wk | LED face boards need a metal-core or thick-copper stack for heat. Ask for the impedance and stack-up report, and an IPC-6012 Class 2 certificate. |
| 275 nm UV-C LEDs (4 per Core) | Incoming QC | 8–14 wk | Costliest part. Quote two power classes: Chinese 10–15 mW at ~$1.40 and tier-1 20–40 mW at ~$3.00. Ask for binned radiant flux, L70 data at 275 nm, and a second source. |
| ~400 mAh Li-ion cell with protection | Incoming QC | 6–10 wk | UN38.3 and IEC 62133-2 reports per cell model. A round or custom shape adds an MOQ and a mold. Batteries ship as dangerous goods, so ask which forwarder the cell maker uses. |
| 316 stainless shell halves (deep-drawn) | Incoming QC | 6–8 wk + dies | Deep-draw and trim dies (~$22k) are Lumora-owned and held at the shell supplier. The face must be non-metal for Qi and BLE (see the RF face station). Ask for a weld-seam flatness spec and passivation per ASTM A967. |
| JGS1 quartz windows Ø21.2 × 1 mm | Incoming QC | 4–6 wk | Ask for transmission at 275 nm (≥85%) on every lot, edge-chip limits, and a polish spec. |
| UV-stabilized PP resin + colorant | Mold collar | 2–4 wk | Food-contact grade (FDA 21 CFR 177.1520) with a UV stabilizer that's also food-contact listed. Ask for the letter of guarantee. |
| Printed kit box, insert, carton | Kit + AQL | 3–4 wk | Plan an ISTA 3A drop test on the packed kit. Keep the battery mark and UN3481 label artwork ready. |

## Station by station

### 1. Incoming quality control (IQC) (new)

Sample-inspect each incoming lot against the approved specs before it reaches the line. Modelled per unit as an average across lot sampling.

| Equipment | Owner | Est. cost each |
|---|---|---|
| UV-C radiometer + integrating sphere (LED flux sample) | Lumora | $18,000 |
| Cell OCV / internal-resistance tester | CM | $3,000 |
| Stereo microscope, calipers, pin gauges | CM | $4,000 |

| Tooling | Owner | Est. cost | Lead time |
|---|---|---|---|
| Go/no-go gauges for shells and quartz | Lumora | $2,500 | 2 wk |

**Quality gate:** AQL sampling per ANSI Z1.4 (Level II, AQL 0.65 for LEDs and cells). LEDs: radiant flux and peak wavelength per lot. Cells: OCV/IR on 100%.

**Supplier considerations:**
- Most CMs don't own a UV-C radiometer. Plan to supply one, or pay the LED maker's lab for per-lot data.
- Ask the CM how it quarantines a failed lot and who pays for the return.
- Write the lot-traceability rule now: every Core's serial links to its LED, cell and shell lot numbers.

### 2. PCB SMT assembly

Print solder paste, place parts and reflow an 8-up panel: nRF52 module, LED driver, charger, hall sensor, water sensor and IMU.

| Equipment | Owner | Est. cost each |
|---|---|---|
| Stencil printer + SPI | CM | $60,000 |
| Pick-and-place line | CM | $160,000 |
| Reflow oven (8–10 zone) | CM | $60,000 |

| Tooling | Owner | Est. cost | Lead time |
|---|---|---|---|
| SMT stencils (main + LED face boards) | Lumora | $800 | 3 days |
| Panel carriers / support pins | Lumora | $2,200 | 1 wk |

**Quality gate:** SPI on paste, then AOI downstream. X-ray sample on the QFN/module pads at first article.

**Supplier considerations:**
- Ask for the CM's SMT line count and current utilization. A 10k/month Core needs well under one line, so ask about minimum run and changeover charges.
- A pre-certified BLE module (~$3.60) avoids a full FCC intentional-radiator test. Confirm the CM's module distributor and lead time.
- Ask whether they hold MSL-rated dry storage for the module and LEDs.

### 3. Automated optical inspection

Inline 3D AOI after reflow. Confirmed defects go to a hot-air rework bench.

| Equipment | Owner | Est. cost each |
|---|---|---|
| 3D AOI | CM | $70,000 |
| Hot-air rework station | CM | $3,000 |

| Tooling | Owner | Est. cost | Lead time |
|---|---|---|---|
| AOI program + golden board | Lumora | $1,000 | 1 wk |

**Quality gate:** 100% AOI. First-pass yield logged per panel serial.

**Supplier considerations:**
- Ask for AOI false-call rates and who owns the program changes after an ECO.
- Request the defect Pareto weekly during the first run.

### 4. Depanel, flash firmware & functional test

Route the panel apart, program the nRF52, then a bed-of-nails functional test: BLE RSSI, charger, LED-driver current, sensor reads.

| Equipment | Owner | Est. cost each |
|---|---|---|
| Router depaneler | CM | $15,000 |
| Test PC + programmers | CM | $5,000 |

| Tooling | Owner | Est. cost | Lead time |
|---|---|---|---|
| 4-nest bed-of-nails FCT fixture | Lumora | $9,000 | 3–4 wk |
| Test firmware + station software | Lumora | in-house | in-house |

**Quality gate:** 100% FCT. Every result written to the unit's serial record (pass/fail and measured values).

**Supplier considerations:**
- Lumora writes and owns the test software. Ask whether the CM's MES can take the results through an API or CSV.
- Ask who debugs failures and the rework loop limit (usually 2 attempts).

### 5. UV-C LED & photodiode placement

Place 2 × 275 nm 3535 LEDs per face plus the UV photodiode, with a second reflow on the face boards.

| Equipment | Owner | Est. cost each |
|---|---|---|
| Benchtop reflow / vapor-phase | CM | $25,000 |
| LED forward-voltage tester | CM | $6,000 |

| Tooling | Owner | Est. cost | Lead time |
|---|---|---|---|
| Face-board placement and reflow jig | Lumora | $3,000 | 2 wk |

**Quality gate:** Forward-voltage and optical power spot check per board. UV-C eye-safety interlock on the test station.

**Supplier considerations:**
- This is the costliest scrap on the line ($4.80+ per Core in LEDs). Ask how they rework a lifted LED without overheating it.
- UV-C exposure risk: ask for shielded test boxes and operator PPE rules.
- LED tier changes the whole cost model. Get both quotes before committing to the board design.

### 6. Quartz window bonding — design decision

Bond the JGS1 discs into each shell face in a 12-unit cure fixture.

| Equipment | Owner | Est. cost each |
|---|---|---|
| Dispensing robot (silicone) | CM | $18,000 |
| Cure oven | CM | $7,000 |

| Tooling | Owner | Est. cost | Lead time |
|---|---|---|---|
| 12-up bond and cure fixture | Lumora | $6,000 | 3 wk |

**Quality gate:** Bond-line visual and a sampled 275 nm transmission check through the bonded window.

**Supplier considerations:**
- Most adhesives yellow under 275 nm. Specify a UV-C-stable silicone, or a compression gasket, and test both in reliability DVT.
- Ask whether the CM has bonded optics before. Many haven't.

### 7. Li-ion cell, Qi coil & ferrite install

Spot-weld the cell tabs to the protection board, seat the ferrite sheet and Qi receiver coil.

| Equipment | Owner | Est. cost each |
|---|---|---|
| Capacitive-discharge spot welder | CM | $6,000 |
| Cell OCV/IR checker | CM | $2,000 |

| Tooling | Owner | Est. cost | Lead time |
|---|---|---|---|
| Cell/coil seating jig | Lumora | $2,000 | 2 wk |

**Quality gate:** OCV before and after weld. Weld pull test on a sample per shift.

**Supplier considerations:**
- Li-ion handling: ask for the CM's battery storage, fire procedures and their dangerous-goods export experience.
- Ferrite and coil alignment sets Qi efficiency. Ask for a coil-to-ferrite position tolerance on the jig.

### 8. Non-metal RF/Qi face fit (new) — open issue

Fit the non-metal face (overmolded polymer or ceramic ring) that lets Qi and BLE pass through the steel shell.

| Equipment | Owner | Est. cost each |
|---|---|---|
| Press or bond station | CM | $8,000 |

| Tooling | Owner | Est. cost | Lead time |
|---|---|---|---|
| Face insert mold or ceramic tooling (at the face supplier) | Lumora | $15,000 | 5–6 wk |
| Press jig | Lumora | $2,000 | 2 wk |

**Quality gate:** Seal-surface visual; checked again at leak test and at the final RF/Qi test.

**Supplier considerations:**
- Open DFM question in the RFQ: ask each supplier to propose the face (polymer overmold, zirconia ring, or glass) and how it seals to the steel.
- The face material must be UV-C-stable if light reaches it, and food-contact-safe in water mode.

### 9. Shell sealing: fiber laser seam weld — design decision

Hermetic laser seam weld of the 316 halves. The alternative is an ultrasonic polymer carrier with a compressed gasket (cheaper and reworkable, but a weaker IP68 margin).

| Equipment | Owner | Est. cost each |
|---|---|---|
| Fiber laser welder with rotary axis, Class 1 enclosure | CM or Lumora | $165,000 |
| Fixture chiller | CM or Lumora | $6,000 |

| Tooling | Owner | Est. cost | Lead time |
|---|---|---|---|
| Chilled weld fixture (cell heat-sinking) | Lumora | $18,000 | 4–6 wk |

**Quality gate:** Weld-seam visual and penetration cross-section on a sample per lot. A failed weld is scrap.

**Supplier considerations:**
- The weld is millimetres from a Li-ion cell. Ask for a weld thermal study (thermocouple on the cell) before tooling sign-off.
- Few consumer CMs own a laser welder. Ask whether they'd buy one, subcontract, or want Lumora to consign it.
- Ask for their weld parameter control and how they qualify a new fixture.

### 10. IP68 leak test (pressure decay)

A 4-nest pressure-decay test on every Core as a line proxy for IP68. The 1.5 m / 30 min immersion is a sample type test.

| Equipment | Owner | Est. cost each |
|---|---|---|
| Pressure-decay leak tester (4-channel) | Lumora | $30,000 |

| Tooling | Owner | Est. cost | Lead time |
|---|---|---|---|
| Sealed test nests | Lumora | $6,000 | 3 wk |

**Quality gate:** 100% leak test against a correlated reject limit; immersion and thermal-shock samples per lot.

**Supplier considerations:**
- Ask the CM to correlate the decay limit to real immersion failures during the pilot run.
- Ask for daily calibration with a reference leak.

### 11. UV output calibration

Run a dose cycle in a dark box against a reference UV-C meter and store each Core's photodiode gain, so it can verify its own dose in the field.

| Equipment | Owner | Est. cost each |
|---|---|---|
| Dark-box calibration rig with reference meter | Lumora | $20,000 |

| Tooling | Owner | Est. cost | Lead time |
|---|---|---|---|
| 2-up calibration nests | Lumora | $7,000 | 3 wk |

**Quality gate:** 100% calibration; values stored to the serial record. Reference meter recalibrated yearly (traceable).

**Supplier considerations:**
- This rig is Lumora-specific. Plan to build and ship it to the CM, and train their technicians.
- Ask the CM for an interlocked enclosure: no open UV-C on the floor.

### 12. Burn-in (charge + UV cycling)

Four hours in 240-slot Qi racks to catch early LED, cell and seal failures.

| Equipment | Owner | Est. cost each |
|---|---|---|
| 240-slot Qi burn-in rack | Lumora | $9,000 |

| Tooling | Owner | Est. cost | Lead time |
|---|---|---|---|
| Rack firmware + logging | Lumora | $3,500 | 3 wk |

**Quality gate:** 100% burn-in with per-slot logs; a long-duration sample (24 h+) each lot during NPI.

**Supplier considerations:**
- Racks hold a lot of finished Cores as WIP. Ask for floor space and fire suppression near charging Li-ion.
- Ask whether the rack can run the UV cycle inside a closed cabinet.

### 13. Final RF & Qi functional test (new)

Through the sealed shell: BLE output power and sensitivity in a shield box, Qi charge current, interlock (hall + magnet) and the water sensor.

| Equipment | Owner | Est. cost each |
|---|---|---|
| RF shield box + BLE tester | Lumora | $18,000 |
| Qi transmitter test load | Lumora | $4,000 |

| Tooling | Owner | Est. cost | Lead time |
|---|---|---|---|
| 4-nest shield-box fixture | Lumora | $6,000 | 3 wk |

**Quality gate:** 100% final functional test on the sealed unit. Results stored to the serial record.

**Supplier considerations:**
- This proves the RF/Qi face works on every unit. It's the test that would catch a metal-face design mistake.
- Ask the CM whether they have shield boxes in-house.

### 14. Final QA, laser mark & Core pack

Visual check, laser-marked serial and compliance marks, last BLE ping, Core into its retail tray.

| Equipment | Owner | Est. cost each |
|---|---|---|
| Fiber laser marker | CM | $6,000 |

| Tooling | Owner | Est. cost | Lead time |
|---|---|---|---|
| Marking fixture + artwork | Lumora | $1,500 | 1 wk |

**Quality gate:** Visual to a cosmetic standard with limit samples.

**Supplier considerations:**
- Agree cosmetic limit samples (scratches on 316) before the pilot run.
- Serial scheme must link to the app and the warranty system.

### 15. Injection molding: 63-400 collar

UV-stabilized PP in a 4-cavity unscrewing mold on a ~150 t press. The internal thread needs an unscrewing core.

| Equipment | Owner | Est. cost each |
|---|---|---|
| 150 t injection press | CM | $85,000 |
| Resin dryer + loader | CM | $10,000 |

| Tooling | Owner | Est. cost | Lead time |
|---|---|---|---|
| 4-cavity unscrewing mold, 63-400 collar (P20/H13 steel) | Lumora | $24,000 | 6–8 wk + T1 |

**Quality gate:** First-article dimensional report; go/no-go thread gauge each hour; torque and leak test on a real bottle.

**Supplier considerations:**
- Mold quotes: $18–30k for the collar; Stanley/Owala-style lid adapters $35–60k each. Specify steel, cavitation, shot life (≥500k) and who owns the mold.
- Ask for T1 samples and up to two rounds of mold changes in the price.
- Thread fit across bottle brands varies. Ask for a tolerance study on three real bottles.

### 16. Collar gasket & interlock magnet

Press the 6 × 2 mm magnet into the pocket floor (polarity checked) and fit the silicone neck gasket.

| Equipment | Owner | Est. cost each |
|---|---|---|
| Arbor press | CM | $1,500 |

| Tooling | Owner | Est. cost | Lead time |
|---|---|---|---|
| Magnet press jig with polarity sensor | Lumora | $2,500 | 2 wk |

**Quality gate:** 100% polarity check (a reversed magnet means the lid interlock never arms).

**Supplier considerations:**
- Magnet: food-contact coating or fully encapsulated. Ask for coating spec and salt-spray test.
- Gasket: food-contact silicone (FDA 21 CFR 177.2600).

### 17. Injection molding: drop-in cage

Same resin and press class as the collar, 4-cavity mold.

| Equipment | Owner | Est. cost each |
|---|---|---|
| 150 t injection press (shared with collar) | CM | $85,000 |

| Tooling | Owner | Est. cost | Lead time |
|---|---|---|---|
| 4-cavity cage mold | Lumora | $12,000 | 5–6 wk + T1 |

**Quality gate:** First-article report; snap-lip retention force on a sample per shift.

**Supplier considerations:**
- Cage and collar can share a press and a molder. Quote them together.
- Ask for a family-mold option for the first 2,000 kits to save tooling.

### 18. Stainless weight insert press

Press the Ø30 × 4 mm stainless weight into the cage base.

| Equipment | Owner | Est. cost each |
|---|---|---|
| Pneumatic press | CM | $4,000 |

| Tooling | Owner | Est. cost | Lead time |
|---|---|---|---|
| Insert press die | Lumora | $1,500 | 2 wk |

**Quality gate:** Push-out force on a sample per shift.

**Supplier considerations:**
- 316 weight, passivated (food contact).
- An overmolded insert removes this station but needs a pricier mold. Ask for both quotes.

### 19. Kitting, pack-out & pre-shipment AQL

Core + collar + cage into the printed box with the insert card; seal, label, case-pack, palletize. A third-party AQL inspection before each shipment.

| Equipment | Owner | Est. cost each |
|---|---|---|
| Pack bench, label printer, carton sealer | CM | $5,000 |
| Scale + barcode scan to the shipment record | CM | $1,500 |

| Tooling | Owner | Est. cost | Lead time |
|---|---|---|---|
| Kitting tray + label templates | Lumora | $2,000 | 1 wk |

**Quality gate:** Pre-shipment AQL (Level II; critical 0, major 1.0, minor 2.5) by SGS, Intertek or QIMA, paid by Lumora per inspection. ISTA 3A drop test on the first lot.

**Supplier considerations:**
- Batteries in equipment ship under UN3481 (PI 967). Ask the CM and forwarder for the dangerous-goods paperwork.
- Agree who pays for re-inspection after a failed AQL (normally the CM).
- Hold a 5% warranty reserve and 1–2% spare Cores per shipment.
