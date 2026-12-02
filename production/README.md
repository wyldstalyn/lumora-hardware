# production/: getting ready to talk to manufacturers

**Status (2026-12-02):** concept stage. No money raised, no supplier contacted, nothing tested. Lumora is a crowdfunded,
open-source build. Pricing: $79 regular / $59 for the first 2,000 founders.

| File | What it is |
|---|---|
| `rfq.html` | The full RFQ package as one printable page (Print → Save as PDF). Published copy (private until shared): https://claude.ai/artifact/HG2R7RPpbCCLemx6jnTvtg |
| `product-brief.md` | One-page brief for suppliers |
| `engineering-spec.md` | Core, 63-400 collar, drop-in cage and optional dock: dimensions, materials, electrical, open issues |
| `bom-targets.csv` | BOM with sim prices and target prices at 10k and 50k |
| `rfq-requirements.md` | Volumes, testing and certification, quality requirements, NDA-lite note |
| `rfq-questions.md` | Questions every supplier answers |
| `quote-comparison.csv` | Weighted scoring sheet for quotes |
| `sim-review.md` | Credibility review of `/sim` against public benchmarks, and the changes it needs |
| `ces-2027-targets.csv` | CES 2027 exhibitors and others relevant to building the Core (booths from the official directory) |
| `ces-2027-plan.md` | Show facts, top 10, day plan, and what needs the founder |
| `production-line.md` | All 19 line stations: machines needed at 2k / 10k / 50k a month, equipment (CM vs Lumora-owned), custom tooling, quality gates and supplier considerations. Generated from `line-stations.json` by `build_line_md.py` |
| `../renders/line.html` | Live 3D simulation of the same line. Published: https://claude.ai/artifact/TpXAuzB3YWCxequLhWUGgE |
| `../renders/index.html` | End-to-end 3D product renders (charge → lid mode → drop-in mode → exploded Core). Published: https://claude.ai/artifact/UoFLZ5xPmStekrQRVgRX9r |
| `outreach-drafts.md` | Meeting-request emails and a 60-second booth intro. **Drafts, not sent.** |

Supplier pricing we receive stays private. Everything else here is public.
