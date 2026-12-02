# CES 2027 manufacturer plan

> **Read first.** No money has been raised. Lumora is a **crowdfunded, open-source build**: tooling and the first run are paid for by
> preorders. Pricing: **$79 regular, $59 for the first 2,000 founders**. Nothing here has been sent, submitted or registered.
> Every outreach below is a draft for the founder to send.

## Show facts (checked 2026-12-02)
- **Dates:** CES 2027 runs **Wednesday–Saturday, January 6–9, 2027**, in Las Vegas (LVCC, Venetian Expo and hotel venues).
- **Badge: yes, you need one.** CES is trade-only and badges aren't mailed. You pick up your own badge in Las Vegas (hotel and
  Monorail pickup sites open from about Jan 2) with your registration confirmation and a government photo ID.
- **Cost:** Standard Pass **$349** (the $149 early rate ended Nov 30). Premium $1,750. Paid registrations cancelled in writing by
  **Dec 9, 2026** are refunded minus $50. Registration is handled only by CES/Maritz. Ignore anyone else selling badges or "attendee lists."
- **Hotels:** onPeak is the official housing agent.
- Sources: ces.tech registration info and the 2027 badge-pickup flyer (https://www.ces.tech/attendee-guides/registration-information/,
  https://www.ces.tech/media/2bgnt0uj/ces-2027-badgepickup_929.pdf).

## How the target list was built
Every company in `ces-2027-targets.csv` was searched by name in the **official CES 2027 exhibitor directory**
(exhibitors.ces.tech) on 2026-12-02. Booth numbers are copied as listed. **Halls aren't given**: check the CES app or floor map,
because booths can still move. "NOT FOUND" means a name search returned nothing on that date. It doesn't prove the company won't be
there: their staff may walk the show or sit inside a distributor's or pavilion's booth. No contact names are listed. Use booth staff,
the company's website contact or sales form, or the CES meeting planner.

**Notable gaps:** none of the UV-C specialists except ams OSRAM and Stanley Electric (Seoul Viosys, Nichia, Violumas, Crystal IS) and
none of the bottle brands (LARQ, Stanley/PMI, Owala, Hydro Flask, YETI, Thermos, CamelBak, Brita) showed up in the directory.
Contact those directly before or after CES.

## Top 10 for CES (priority A, all confirmed in the directory)
| # | Company | Booth (as listed) | Why |
|---|---|---|---|
| 1 | Intertek | 14116 | One lab for IEC 62471, 62368-1, FCC, IP68 |
| 2 | UL Solutions | 13303 | Second cert quote |
| 3 | SGS North America | 12314 | Cert + factory audits + pre-shipment inspection |
| 4 | ams OSRAM | San Polo 3401B / 3402 | Tier-1 UV-C LEDs + UV sensors (book ahead) |
| 5 | Stanley Electric | W320 | Second UV-C LED source |
| 6 | Nordic Semiconductor | 52039 / Suite 30-218 | nRF52 + intros to ODMs that ship Nordic designs |
| 7 | Grepow | 27645 | Custom round cell for the puck |
| 8 | TDK | 21907 | Qi Rx coil + ferrite, IMU |
| 9 | Guangdong Xinbao Electrical Appliances | 53371 | Small-appliance ODM, turnkey candidate |
| 10 | Huayu Electrical Appliance Group | 51266 | ODM/OEM, turnkey or molding candidate |

Next tier (B): Shenzhen Toptech Manufacturing (51566), Korea Pavilion/KOTRA (for a Seoul Viosys intro), TEEMA Taiwan (4577),
Texas Instruments (N115–N117), PKCELL (31360), Murata (4300).

## Plan

**Now → mid-December**
1. ✅ The founder is **registered and attending** (Standard pass, Industry Attendee). Pick up the badge in person from Jan 2 with photo ID.
2. ✅ Hotel booked for Jan 6–9 (details kept in the founder's private trip notes, not in this repo).
3. Send the priority-A meeting requests from `outreach-drafts.md` (ams OSRAM and Nordic suites need appointments). *User action.*
4. Email Seoul Viosys, Nichia, Violumas and Crystal IS directly for samples and pricing (they aren't in the directory).

**Before the show (by Jan 2)**
5. Load the 3D renders (`renders/index.html`) on a tablet for booth conversations. Print 30 copies of the RFQ one-pager (`rfq.html` → PDF) with a QR code to the repo. Business cards.
6. Bring looks-like parts: SLA prints of the Core, 63-400 collar and cage from `/cad/stl`, plus a Nalgene to show fit. **Don't
   power-demo UV-C on the floor.** There's no IEC 62471 result yet.
7. Load the top 10 into the CES app planner and group them by venue to save walking.

**At the show (Jan 6–9)**
8. Wed Jan 6: arrival day. Pick up badges, then LVCC labs (Intertek, UL, SGS) and TI in the afternoon.
   Thu Jan 7: component makers (Stanley Electric, TDK, Murata, Grepow, batteries). Fri Jan 8: Venetian Expo (Nordic 52039, Xinbao, Huayu,
   Toptech, Korea and Taiwan pavilions). Sat Jan 9 (last day, usually shorter hours): ams OSRAM / Goertek meeting rooms if booked, then follow-ups.
   *(The venue grouping is inferred from booth-number ranges. Confirm in the CES app.)*
9. **Two-person team.** The founder pitches the product. A colleague with supply-chain and ERP experience runs the supplier side:
   MOQs, lead times, payment terms, traceability (serial/lot data feeds), EDI/ERP integration, and the quote-comparison scoring. Split up
   on Thursday and Friday to cover twice the booths, and compare notes each evening.
10. At each booth: 60-second intro (script in `outreach-drafts.md`), hand over the one-pager, and get a named follow-up contact and an email.
11. Log every conversation in a copy of `ces-2027-targets.csv` (who, ask, next step, date).

**After the show (by Jan 23)**
12. Send the full RFQ package to every interested supplier. Ask for quotes by Feb 20.
13. Score the quotes in `quote-comparison.csv`. Publish anonymized ranges in the open sim. Keep supplier prices private.

## Needs the user (not done here)
- Registration and hotel are done. Still to do: badge pickup in Las Vegas with photo ID, and the colleague's own badge and room.
- Approve and **send** each meeting request. Fill in your name, email and phone.
- Request meetings and save the top 10 in the **CES app / My Show Planner**, signed in with the email you registered with.
- Decide which bottle brands to approach later, and when.
- Choose the public product name before printing materials ("Lumora" is a working name; a trademark check is pending).
