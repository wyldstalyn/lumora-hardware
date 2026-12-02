# Factory simulator: credibility review

Reviewed 2026-12-02 against `sim/index.html` at commit `543d9ad` (live copy:
https://claude.ai/artifact/HWQTQ4vTWenqVxQDyghSva). This review doesn't change the sim;
another workstream owns `sim/`. Read it as a list of suggested edits for whoever owns it.

**Bottom line.** The sim is well built. It models yield, rework, queueing, CM billing and a funding plan, and it's honest that
its numbers are estimates. A manufacturer will still push back on four things:

1. **Physics.** The Core uses a sealed 316 stainless shell, but Qi charging and Bluetooth don't work through a closed steel can.
   No CM will quote the design until the shell has a non-metal face for the coil and antenna. Nothing in the sim or BOM covers this.
2. **Duty is far too low for China.** The sim uses 10%. A China-built kit pays about **37.5%** today. Vietnam is about 12.5%, and
   USMCA-qualifying Mexico is about 0%. (Details are in the tariff section. Confirm with a broker.)
3. **Several part prices are optimistic.** The main ones are the UV-C LEDs (if we want tier-1, 20 mW-class parts), a pre-certified
   BLE module, and the stainless shell.
4. **CM margin and tooling run low.** An 8% CM margin is what a tier-1 EMS charges a big customer. A small first-time customer
   usually pays 10–15% (sometimes more), plus material markup. The threaded 63-400 collar needs an unscrewing or collapsing-core
   mold, which costs more than the $16k in the sim.

If we use the suggested values below, the landed kit cost at 10k/month rises from about **$26.6** to roughly **$39 from China**
or **$32 from Vietnam** with Chinese 10–15 mW LEDs, and to about $50 / $41 with tier-1 LEDs. That still works at
the $79 price, but the $59 founder tier gets thin. See the last section.

> **Update (2026-12-02, sim commit `c967d78`):** the sim owner has folded these recommendations into `sim/index.html`: country and
> LED-tier switches, 12% CM margin plus 5% material markup, the new BOM lines, IQC / RF-face / final RF-Qi stations, the NPI ramp,
> realistic molds, warranty, a tornado chart and CSV export. The sim's landed kit at 10k/month is **$41.9 China / $34.2 Vietnam /
> $30.5 Mexico** with Chinese LEDs, and $53.3 / $43.5 / $38.7 with tier-1 LEDs. That's about $2–3 above the hand estimates in §7,
> which left out the 5% material markup, AQL inspection and the ramp OEE. **Use the sim's figures from now on.** At those costs, a China-built kit
> with Chinese LEDs needs roughly 115k backers at $59/$79 to fund the line (Vietnam: about 41k), so country of assembly is now the
> biggest single decision.

Verdicts: ✅ plausible · ⬇️ too low · ⬆️ too high · ❓ can't judge without a quote.

---

## 1. Bill of materials (sim prices are at ~10k units)

| Sim item | Sim value | Verdict | Benchmark and reasoning | Suggested value |
|---|---|---|---|---|
| 4 × UV-C LEDs, 270–280 nm | $4.80 ($1.20 each) | ⬇️ for tier-1 / ✅ for Chinese 10–15 mW parts | Distributor prices for efficient 3535 UV-C parts run about **$0.13–0.28 per mW** at reel quantities. Examples: ams OSRAM 40 mW at $5.07–5.35 for 250–500 pcs, and Vishay VLMU35 37 mW at $7.56 for 250+ (RS/Newark listings). Low-power parts (2.5–3 mW) cost far more per mW. At $1.20 each we'd be buying ~5–10 mW Chinese-brand parts, which may not deliver the drop-in-mode dose the dossier assumes (LARQ runs about 1 W electrical). | Model it in two tiers. **Tier-1, ~20–40 mW: $2.50–4.00 each (about $10–16 for 4).** Chinese 10–15 mW: $1.00–1.80 each ($4–7). Lock the LED choice after the dose test, then quote. |
| MCU with BLE + LED driver | $2.20 | ⬇️ if we use a module | A pre-certified nRF52832 module is about **$3.9–4.3 at 1k** (Fanstel BM832). The sim's own FCC note assumes a pre-certified module to keep cert costs down. The $2.20 only works with a bare SoC (about $1.2–1.8 at volume) plus our own RF design, and that means full intentional-radiator FCC/ISED testing. Either choice is fine, but the BOM and certification budget have to agree. | **$3.60–4.20** (module + driver). Or keep $2.20 and raise FCC to ~$15–25k (bare SoC). |
| Li-ion cell ~400 mAh + protection | $1.80 | ✅ | Small LiPo pouch cells with a PCM from Chinese makers (Grepow, PKCELL, EEMB) commonly quote around $1–2 at 10k. A *round* or custom-shaped cell to fill a Ø44 puck costs more. | $1.60–2.20 for a standard rectangle. **$2.50–3.50 for a custom round cell.** |
| Qi receiver coil + IC | $1.60 | ✅ (but see Physics) | A Qi Rx IC (TI BQ51050B class, or cheaper Chinese ICs) plus a small Rx coil fits about $1.2–2.0 at 10k. A ferrite shield is extra and required. | $1.60–2.00, plus **$0.20–0.40 ferrite sheet**. |
| 2 × JGS1 quartz windows | $1.40 ($0.70 each) | ✅ for China volume | Western catalogs charge $60–80 each for one-off Ø20 × 1 mm fused silica (Edmund 22-694). Chinese JGS1 disc makers quote far lower at 10k, typically under $1 for a plain polished disc. Ask for the 275 nm transmission curve and a chamfer spec. | $0.60–1.00 each. Keep $1.40, and add a line for **UV-C-stable seal/adhesive ($0.10–0.30)**. |
| Sensors: UV photodiode, hall, water, IMU | $1.10 | ⬇️ | A SiC/GaN UV-C photodiode alone is typically $0.80–2.50 at volume, and a 6-axis IMU is about $0.40–0.80. | **$1.80–2.80** |
| 316 stainless shell + silicone seal | $2.20 | ⬇️ | Two deep-drawn and trimmed 316 halves with window apertures, plus polishing and passivation, typically run $1.50–3.00 per *pair* at 10k. The sim also omits the RF/Qi face the design needs (see Physics). | **$3.00–4.50** including a non-metal face (glass, ceramic or polymer) |
| Bare PCBs (main + 2 face boards) | $0.60 | ✅ | Three small boards. A rigid-flex or flex link between faces would add $0.50–1.50. | $0.60 rigid. **$1.20–2.00 if rigid-flex.** |
| Starter Kit box + insert | $1.00 | ✅ | A printed folding carton with a molded-pulp insert runs $0.60–1.20 at 10k. | $1.00 |
| Collar resin, UV-stabilized PP (~22 g) | $0.38 | ✅ | PP is about $1.2–1.8/kg plus a UV masterbatch. Food-contact grade adds a little. | $0.40 |
| Interlock magnet + neck gasket | $0.32 | ✅ | An N52 6 × 2 mm disc is about $0.05–0.10. A food-grade silicone gasket is about $0.10–0.20. | $0.30 |
| Cage resin (~14 g) | $0.22 | ✅ | | $0.25 |
| Stainless weight insert 30 × 4 mm | $0.40 | ✅ | About 22 g of 304 or 316 slug, blanked or cut. | $0.40 |
| *(missing)* Battery-to-board flex, connector, small parts, labels | — | ⬇️ | Not in the BOM. | **+$0.40–0.80** |
| *(missing)* Material markup by CM | — | ⬇️ | CMs typically add **3–8%** on parts they buy for you. | Add as a parameter, default 5% |

**BOM sensitivity.** `bomExp = 0.08` means about 12% cheaper at 50k than at 10k. That's reasonable for electronics, but LEDs and cells
often fall less than that. Treat it as a range.

## 2. Process and line

| Assumption | Sim value | Verdict | Notes | Suggested |
|---|---|---|---|---|
| CM labor rate (loaded) | $6.50/h | ✅ for Shenzhen | Shenzhen CMs typically bill direct labor at about $4–8/h. Vietnam is about $3–5/h. Northern Mexico is about $5–8/h. | Make it a per-country parameter |
| OEE 0.80, max utilization 0.85 | — | ⬆️ for NPI | Most new lines run at 50–65% OEE in the first 2–3 months. | 0.60 for the 2k founder run, 0.75 at 10k, 0.80 at 50k |
| Core scrap ≈ 9% | ~9.2% | ✅ (honest for NPI) | First runs of a sealed, welded device commonly scrap 5–15%. A manufacturer will respect a realistic number. | Keep it, but show a ramp: 12% at EVT/DVT, 6% at mass production |
| Laser weld next to a Li-ion cell | flagged | ✅ (good flag) | It's a real risk and the sim already calls it out. | Keep it. Add a thermal-study NRE line ($3–6k). |
| Burn-in 4 h, 240-slot racks | — | ✅ | A reasonable proxy. Many CMs will propose a 100% short burn-in (30–60 min) plus a 4 h sampled burn-in. | Offer both as options |
| IP68 per-unit pressure decay | 60 s, 4 nests | ✅ | Standard approach. | Add a periodic 1.5 m/30 min immersion sample (AQL) |
| Missing stations | — | ⬇️ | No incoming QC (LED wavelength/flux bin check, cell OCV/IR), no RF/BLE test in the final enclosure, no Qi charge test through the finished shell, no final drop/visual AQL. | Add IQC + final RF/Qi functional test (about +$0.15–0.30/kit) |

## 3. Tooling (one-time)

| Item | Sim value | Verdict | Benchmark | Suggested |
|---|---|---|---|---|
| 63-400 collar mold (4-cav) | $16,000 | ⬇️ | A simple 2–4 cavity P20/H13 mold in China is about **$5–10k** (ZetarMold, HLH vendor tables). An *internal thread* needs an unscrewing or collapsible-core mold, which typically costs 1.5–3× a straight-pull tool. | **$18–30k** |
| Drop-in cage mold (4-cav) | $12,000 | ✅ | Straight-pull, ribs, snap lip. | $8–14k |
| Core shell dies (316 deep-draw + trim, both halves) | $22,000 | ✅ | Progressive or transfer draw dies for small 316 cups typically run $15–40k. | $20–35k |
| Brand lids (Stanley, Owala) | $28,000 each | ⬇️ | These are multi-part lids with straws, hinges and seals, so usually 2–4 molds each. | **$35–60k each** |
| Brand lids (Hydro Flask, Yeti screw caps) | $20,000 each | ✅ | Unscrewing molds. | $20–30k |
| Test fixtures, leak testers, UV calibration rigs | computed | ✅ | CMs usually charge NRE for custom fixtures, and we own them. | Keep, and state that we own them |
| Mold rework T1 → T2 | $8,000 | ✅ | Typical. | $5–10k per mold family |

## 4. Certification and testing (one-time)

| Item | Sim value | Verdict | Benchmark | Suggested |
|---|---|---|---|---|
| IEC 62471 photobiological safety | $6,000 | ✅ | Usually quote-only. Typical small-lamp/LED-product quotes run $3–8k. | $4–8k |
| UN38.3 | $8,000 | ⬆️ for the cell / ✅ for the pack | A vendor estimate puts UN38.3 at about **$5–7k and 4–6 weeks**, with about 16 packs needed (Epec). The *cell* maker should supply the cell report for free. We only pay if our cell + PCM pack is new. | $0–7k; require it from the cell supplier |
| IEC 62133-2 (cell/pack safety) | missing | ⬇️ | Retailers and Amazon ask for it. Usually the cell supplier provides it. | Add $0–4k |
| FCC Part 15 + Bluetooth SIG | $15,000 | ✅ with a module | Using a pre-certified module needs Part 15B/SDoC (about **$2–4k**) plus a Bluetooth SIG declaration and membership. SIG fees vary by tier (compliancegate lists $3.5k–52.5k). A bare SoC needs full 15.247 testing (about $4k+ at a lab, SparkFun) plus RF exposure. | $10–15k with a module. $15–25k with a bare SoC. |
| Qi (WPC) certification | missing | ❓ | Only needed to use the Qi logo. Optional if we say "wireless charging." | Optional line, off by default |
| EPA establishment + label review | $1,500 | ✅ | EPA establishment registration itself has no fee; this covers consultant or label review time. | Keep |
| IP68 type test | $3,000 | ✅ | | Keep |
| Food contact (resins) | $3,000 | ⬇️ | It also has to cover the **Core** itself: 316 steel, seal and window adhesive all touch drinking water. | $5–8k |
| IEC 62368-1 | $12,000 | ✅ | | Keep |
| Efficacy lab tests | $12,000 | ✅ | | Keep |
| Reliability (DVT): drop, dishwasher, thermal cycling, salt spray, UV aging of plastics | missing | ⬇️ | Every CM will ask whether these were done. | Add $6–12k |
| CE/UKCA (EU/UK sales) | missing | ❓ | Only if we ship backers outside the US. Kickstarter backers will be international. | Add $6–10k as an option |

## 5. Commercial terms and duty

| Assumption | Sim value | Verdict | Benchmark | Suggested |
|---|---|---|---|---|
| CM margin | 8% | ⬇️ | Large EMS firms report about 5–10% gross margin on big programs. Asia-Pacific EMS fell to roughly **4–7% in 2025** for top customers, and higher-complexity wearables earn about 18–22% (market-research summaries). A small new customer pays more. | **12% base, 15% at the 2k founder run** |
| CM changeover allowance | +25% | ✅ | | Keep |
| Freight $0.85/kit (sea, China → US) | $0.85 | ✅ | Plausible for an FCL/LCL share of a ~0.3 kg kit. Li-ion devices ship as UN3481 (Class 9), which adds a dangerous-goods surcharge. | $0.90–1.20 |
| **Duty + tariff** | **10%** | **⬇️ (China)** | **HTS:** CBP ruling **N305669** classed the LARQ UV-C bottle and its cap (imported separately) in **8421.21.0000** (water purifying machinery), which has a general rate of Free. **China:** Section 301 duty on 8421 goods (25% on the China List 3 lines — confirm our 10-digit line is on it) plus the new 12.5% Section 301 tier that replaced the lapsed Section 122 surcharge on 2026-07-24, for **≈ 37.5%**. **Vietnam:** reported in the 12.5% tier. **Mexico:** USMCA-qualifying goods stay duty-free. Sources are secondary and still moving. Confirm with a customs broker and get a binding ruling (19 CFR 177). | **China 37.5% · Vietnam 12.5% · Mexico (USMCA) 0% · Mexico (non-qualifying) as listed** |
| Payment terms | 40% deposit / 60% balance | ✅ | 30/70 or 50/50 is common for new customers. | Keep, and add a toggle |
| Warranty / returns reserve | missing | ⬇️ | First-generation hardware typically reserves 3–8% of revenue. | Add 5% |
| Third-party inspection (pre-shipment AQL) | missing | ⬇️ | About $300–400 per man-day. | Add about $0.05/kit |

## 6. Physics and design problems a CM will raise immediately

These aren't cost inputs, but they decide whether a manufacturer takes the package seriously.

- **Qi and BLE through stainless.** A closed 316 can blocks Bluetooth, and its eddy currents heat up in a Qi field, so charging
  won't work. **Fix:** make one face (or a ring) non-metallic, such as glass, zirconia or a PPSU/PC polymer cover, and put the
  coil and antenna behind it. Another option is a polymer body with a stainless trim ring. Quartz is RF-transparent, but the
  Ø22 mm windows are small and the LEDs and photodiode already sit behind them.
- **Water sensing in a sealed metal shell.** Capacitive sensing needs a non-metal area. Conductivity sensing needs two isolated
  electrodes, which a seam-welded shell can't provide. Say which method we're using.
- **Dose before price.** The LED tier (5 mW vs 40 mW) changes cost, battery size and run time by multiples. Run the dose test
  on works-like units first, then quote.
- **Cage OD vs bottle mouths.** The cage is Ø52 mm. Measure the inner mouth diameter of every target bottle before tooling.

## 7. What the numbers look like with the suggested values

These are rough hand estimates at 10k kits/month. A manufacturer's quote replaces them. **Superseded by the sim (see the update at the top): $41.9 / $34.2 / $30.5 with Chinese LEDs.**

| | Sim today | China (suggested) | Vietnam (suggested) |
|---|---|---|---|
| Materials, whole kit (tier-1 LEDs / Chinese LEDs) | $18.0 | ~$28 / ~$21 | ~$28 / ~$21 |
| Conversion + tooling amortization + scrap | $3.6 | ~$4.0 | ~$3.6 |
| CM margin (12%) | $1.7 (8%) | ~$3.8 / ~$3.0 | ~$3.8 / ~$3.0 |
| Duty | $2.3 (10%) | ~$13.4 / ~$10.5 (37.5%) | ~$4.4 / ~$3.4 (12.5%) |
| Freight | $0.85 | ~$1.0 | ~$1.0 |
| **Landed kit** | **$26.6** | **~$50 / ~$39** | **~$41 / ~$32** |

The Vietnam column assumes Vietnam labor is similar or cheaper and the same parts are shipped in. Chinese 10–15 mW LEDs cut about $7
from materials. **The key decision is LED tier × country of final assembly.** Final assembly in Vietnam or Mexico protects the $59 founder
price. China final assembly with tier-1 LEDs doesn't.

---

## Changes the sim needs before a manufacturer will take it seriously

In priority order. All of these are for the `sim/` owner, and none of them were made here.

1. **Fix the architecture in the model.** Add an RF/Qi-transparent face part (BOM, a station for bonding or assembling it,
   and seal implications), and say how water is sensed. Without this, a CM will assume the design isn't feasible.
2. **Country-of-origin scenarios.** Add a China / Vietnam / Mexico switch that sets labor rate, duty (37.5 / 12.5 / 0%), freight and
   lead time. Cite HTS 8421.21.0000 (CBP N305669) and date-stamp the tariff assumption.
3. **Quote-ready BOM.** Each line gets a manufacturer part number or "TBD", qty per unit, source (CM-buy or consigned),
   price at 1k / 10k / 50k, and quote date. Add CM material markup (default 5%) and the missing small-parts line.
4. **LED tier selector** tied to target optical power per face, so cost, battery and run time move together.
5. **Industry-standard cost roll-up.** Show materials + markup, conversion (labor + overhead), scrap, profit (12–15%), then NRE
   and tooling on separate lines, with who owns the tooling. This is how a CM quote is laid out, so the two can be compared line by line.
6. **NPI ramp.** EVT / DVT / PVT / MP with yields and OEE that improve over time (for example 60% → 80% OEE, 12% → 6% scrap) instead of one steady state.
   Use separate settings for the 2k founder run (semi-manual) and the 10k and 50k lines.
7. **Missing stations:** IQC (LED bins, cell OCV/IR), final RF + Qi functional test through the finished shell, and pre-shipment AQL.
8. **Missing one-time costs:** IEC 62133-2, reliability DVT, food contact for the Core, optional CE/UKCA and Qi logo,
   and a laser-weld thermal study.
9. **Lead times and MOQs:** LED reels (1–3k), cell MOQ, mold build (6–8 weeks plus T1–T3), certification (6–12 weeks), and a
   calendar view that ties to the funding timeline.
10. **Warranty/returns reserve** (5%) and pre-shipment inspection cost.
11. **Export and versioning.** A "Download assumptions CSV" button and a version and date stamp on screen, so a CM can mark up
    the inputs and send them back.
12. **Sensitivity view.** A tornado chart of landed cost against LED price, duty, yield and CM margin, so buyers see which
    assumptions matter.

## Sources

- UV-C LED distributor prices: RS Online (Würth 275 nm 20/50 mW, Vishay VLMU35 13.5/37 mW, Stanley LEU 2.5 mW, ams OSRAM 40 mW), Newark UV emitters — https://uk.rs-online.com/web/p/uv-leds/2515498 · https://sg.rs-online.com/web/p/uv-leds/2537100 · https://nz.rs-online.com/web/p/uv-leds/2185078 · https://www.newark.com/c/optoelectronics-displays/uv-ir-components/uv-emitters/prl/results/2
- nRF52832 module prices: Fanstel BM832 — https://fanstel.squarespace.com/bm832 ; DigiKey BM832A — https://www.digikey.com.au/en/products/detail/fanstel-corp/BM832A/10296795
- Fused silica window catalog price: Edmund Optics 22-694 — https://www.edmundoptics.com/p/20mm-dia-1mm-thick-uncoated-1-fused-silica-window/48146/
- Mold cost ranges: https://zetarmold.com/?p=52613 · https://hlhrapid.com/blog/injection-molding-cost/ · https://qualityinspection.org/injection-mould-cost/
- UN38.3 cost and sample count: https://blog.epectec.com/why-dot-un-38.3-is-required-for-lithium-batteries
- FCC module certification costs: https://news.sparkfun.com/3124 ; Bluetooth SIG fee range: https://www.compliancegate.com/bluetooth-speakers-regulations-united-states/
- EMS margins: https://www.emsnow.com/?p=48792 · https://www.mordorintelligence.com/industry-reports/asia-pacific-electronic-manufacturing-services-market
- HTS precedent: CBP ruling N305669 (LARQ) — https://open-gov.usebase.io/rulings/N305669 · https://www.cmtradelaw.com/2019/09/customs-ruling-of-the-week-classification-of-the-larq-water-bottle-system/
- 2026 tariff status (secondary sources, verify with USTR / CBP CSMS): https://tarifftracker.ai/guides/china-electronics-tariffs · https://hurricanecommerce.com/the-clock-ran-out-today-here-is-what-replaces-it/ · https://www.tariffstool.com/guides/section-301-replacing-section-122 · https://blog.gettransport.com/logistics-guide/section-122-section-301-tariff-2026-importer-playbook/

*These are planning estimates from public listings, not quotes. Nothing here has been tested or quoted by a supplier.*
