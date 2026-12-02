# RFQ requirements: volumes, testing, certification, quality

## 1. Volumes and schedule (planning, not a commitment)

| Phase | Quantity | Timing (if the campaign funds) | Notes |
|---|---|---|---|
| EVT | ~50 Cores, soft tooling | Campaign close + 2 months | Prototype tooling, 3D-printed or aluminum molds OK |
| DVT / PVT | ~200 kits on production tooling | + 4 months | Units for certification and the reliability suite |
| **Founder run** | **~2,000 kits** (+5% spares ≈ 2,100) | + 6–8 months | First paid delivery to backers. Semi-manual line acceptable. |
| Ramp | **10,000 kits / month** | after founder run, demand-gated | Quote line-up and per-unit cost |
| Scale | **up to 50,000 kits / month** | demand-gated | Quote capacity plan and per-unit cost |
| Extra collars | 10–30% of kit volume | ongoing | Separate line item |

Quotes need to show unit price at **2k (one-off), 10k/month and 50k/month**, with MOQs per part. **Crowdfunding is not money in hand.** POs are
issued only after the campaign funds, and the founder run is our first order.

## 2. Testing and certification each supplier must provide or support

| Item | Who | What we need |
|---|---|---|
| **UN38.3** (cell / pack) | Cell supplier | Test summary for the exact cell + PCM we buy. MSDS/SDS. |
| **IEC 62133-2** | Cell supplier | Certificate or CB report for the cell. |
| **IEC 62471** photobiological safety | Lumora + lab; CM supplies samples | Risk group for the finished Core in each mode. CM builds units to the frozen design. |
| **FCC Part 15** (B, and C if bare SoC) + **ISED** | Lumora + lab; module maker supplies the module grant | If using a module: the FCC ID and integration guide. CM supports RF testing in the final enclosure. |
| **Bluetooth SIG** listing | Lumora | Module QDID from the module maker. |
| **IP68** type test (1.5 m, 30 min) | Lab; CM supplies DVT units | CM's per-unit leak test must be correlated to the type test. |
| **Food contact**: 316 shell, seals, window seal, collar/cage resins | Material suppliers + CM | FDA 21 CFR declarations, LFGB migration tests for any part touching water. |
| **IEC 62368-1** (retail-ready) | Lab; CM supports | Construction review support and critical-component list. |
| **EPA establishment number** (pesticidal device) | **Producing factory** | The factory that makes the Core must register with EPA as a pesticide-producing establishment and file annual reports. **Required.** |
| **RoHS / REACH / Prop 65** | All suppliers | Declarations for every material. |
| **Reliability (DVT)** | CM runs or subcontracts | Drop (1.2 m), dishwasher cycling, thermal cycle, salt spray, UV-C aging of plastics, battery cycle life. |
| Optional: CE / UKCA, Qi (WPC) logo, NSF/ANSI 55 | Lumora decides | Quote support if offered. |

## 3. Quality requirements

**Incoming (IQC)**
- UV-C LEDs: per-reel wavelength and flux bin check on a sample (AQL 0.65), stored dry (MSL per datasheet).
- Cells: OCV and internal-resistance check, date code ≤ 3 months at receipt.
- Quartz: transmission spot check at 275 nm per lot. No chips or cracks under 10× magnification.

**In-line (100% of units)**
- **IP68 leak test:** pressure decay (or helium) on every sealed Core. Pass/fail limit correlated to the 1.5 m/30 min immersion test.
  Log the leak rate per serial number.
- **UV output calibration:** run a cycle against a NIST-traceable reference UV-C radiometer in a fixed fixture. Store the photodiode
  gain in flash. Reject if optical output is outside ±15% of nominal for either face. Log per serial.
- **Functional test:** BLE RSSI through the finished enclosure, Qi charge current through the finished shell, hall interlock (LEDs
  must stay off with no magnet and no water), water-sense, IMU orientation, LED current per string.
- **Burn-in:** at least 30 min charge + UV cycling at 100%, plus a **4 h burn-in on a 5% sample** per lot (or 4 h at 100% for the founder
  run). Re-test UV output after burn-in. Drift > 10% means reject and root-cause.

**Outgoing**
- Pre-shipment AQL inspection (ANSI Z1.4 / ISO 2859-1, level II; critical 0, major 1.0, minor 2.5). We may use a third-party inspector.
- Weekly **IP68 immersion audit**: 5 Cores per 10k, 1.5 m, 30 min, then functional check.
- Lot traceability: serial number ↔ MAC ↔ LED reel lot ↔ cell lot ↔ test data, delivered as CSV with each shipment.

**Process controls**
- First-article inspection (FAI) report for every molded and stamped part, with a CPK study on critical dimensions (thread, pocket Ø, shell OD).
- Change control: no change to LEDs, cell, quartz, seal material or sealing process without written approval and re-qualification.
- Target first-pass yield at mass production ≥ 94% for the Core. Report weekly yield and the top-5 defect Pareto.
- Golden samples signed by both sides and kept at both sites.

## 4. NDA-lite note

Lumora is **open source**. The CAD, BOM, firmware, cost model and this RFQ are public at
https://github.com/wyldstalyn/lumora-hardware. **We are not asking you to sign an NDA, and the RFQ doesn't protect any design
information.**

The only thing we keep confidential is **your pricing**. We'll keep your quote, unit prices, tooling costs and terms private and won't
publish or share them with other suppliers, unless you say otherwise in writing. We may publish **anonymized, aggregated** ranges
(for example "molds quoted $18–30k") in the open-source cost model. If you need a mutual confidentiality agreement covering *your* process
or pricing, send it and we'll review it.

Please don't send us anything you consider a trade secret about your own process. We may not be able to keep it separate from our public files.
