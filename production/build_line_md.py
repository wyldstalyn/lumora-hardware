#!/usr/bin/env python3
"""Build production/production-line.md from production/line-stations.json.

Run from anywhere:  python3 production/build_line_md.py
The same machine-count formula is used by renders/line.html, so the page and this table agree.
"""
import json, math, pathlib

HERE = pathlib.Path(__file__).resolve().parent
D = json.loads((HERE / "line-stations.json").read_text())
P = D["plan"]
S = {s["id"]: s for s in D["stations"]}


def downstream_yield(sid):
    """Share of units entering station sid that become good kits (this station and everything after it)."""
    for route in D["routes"].values():
        if sid in route:
            after = route[route.index(sid):]
            y = 1.0
            for x in after + (["kit"] if route is not D["routes"]["kit"] else []):
                if x in S:
                    y *= S[x]["y"] + (1 - S[x]["y"]) * S[x]["rw"]
            return y
    return 1.0


def machines(sid, kits_per_month):
    s = S[sid]
    avail = P["days"] * P["shifts"] * P["shiftHours"] * 3600 * P["oee"] * P["uMax"]
    units = kits_per_month / downstream_yield(sid)
    passes = 1 + (1 - s["y"]) * s["rw"]          # reworked units go through the station again
    return max(1, math.ceil(units * passes * s["cyc"] / s["b"] / avail))


def money(x):
    return "$" + format(int(round(x)), ",")


vols = P["volumes"]
out = []
w = out.append
w("# Production line: stations, equipment, tooling and supplier considerations")
w("")
w("> Generated from `line-stations.json` by `build_line_md.py`. Don't edit by hand. Interactive 3D version: `renders/line.html`.")
w("> **Planning estimates.** No supplier has quoted. Cycle times and yields match `sim/index.html` where the station exists there;")
w("> stations marked *new* come from `sim-review.md`. Plan basis: "
  f"{P['days']} days × {P['shifts']} shift × {P['shiftHours']} h, OEE {P['oee']:.0%}, max utilization {P['uMax']:.0%}.")
w("")
w("**Who owns what.** *CM* = the contract manufacturer's general equipment (in their hourly rate). *Lumora* = custom tooling, fixtures")
w("and test rigs Lumora pays for and owns. They're held at the CM or supplier and listed in a tooling agreement, so they can move if the CM changes.")
w("")
w("## Machines needed by volume")
w("")
w("| # | Station | Cycle | Batch | First-pass yield | " + " | ".join(f"{v:,}/mo" for v in vols) + " |")
w("|---|---|---|---|---|" + "---|" * len(vols))
order = [x for r in ("core", "collar", "cage", "kit") for x in D["routes"][r]]
for i, sid in enumerate(order, 1):
    s = S[sid]
    cyc = f"{s['cyc'] / 3600:.0f} h" if s["cyc"] >= 3600 else f"{s['cyc']} s"
    name = s["name"] + (" *(new)*" if s.get("new") else "") + (f" — **{s['flag']}**" if s.get("flag") else "")
    w(f"| {i} | {name} | {cyc} | {s['b']} | {s['y']:.1%} | " + " | ".join(str(machines(sid, v)) for v in vols) + " |")
w("")

tot = {v: {"lt": 0, "le": 0, "ce": 0} for v in vols}
for sid in order:
    s = S[sid]
    for v in vols:
        m = machines(sid, v)
        for e in s["equipment"]:
            tot[v]["le" if "Lumora" in e["owner"] else "ce"] += e["cost"] * m
        for t in s["tooling"]:
            # one mold set per press; fixtures per machine
            tot[v]["lt"] += t["cost"] * m
w("## Totals by volume (estimates)")
w("")
w("| | " + " | ".join(f"{v:,}/mo" for v in vols) + " |")
w("|---|" + "---|" * len(vols))
w("| Lumora-owned tooling and fixtures | " + " | ".join(money(tot[v]["lt"]) for v in vols) + " |")
w("| Lumora-owned test rigs and equipment | " + " | ".join(money(tot[v]["le"]) for v in vols) + " |")
w("| CM's own equipment (not paid by Lumora; in the hourly rate) | " + " | ".join(money(tot[v]["ce"]) for v in vols) + " |")
w("")
w("The laser welder is counted as Lumora-owned (\"CM or Lumora\") because few consumer CMs own one. Shell deep-draw dies (~$22k) sit at the shell supplier and aren't in this table.")
w("")

w("## Upstream parts (feed the line)")
w("")
w("| Part | Feeds | Lead time | Consider |")
w("|---|---|---|---|")
for u in D["upstream"]:
    w(f"| {u['name']} | {S[u['feeds']]['short']} | {u['lead']} | {u['consider']} |")
w("")

w("## Station by station")
for i, sid in enumerate(order, 1):
    s = S[sid]
    w("")
    w(f"### {i}. {s['name']}" + (" (new)" if s.get("new") else "") + (f" — {s['flag']}" if s.get("flag") else ""))
    w("")
    w(s["process"])
    w("")
    w("| Equipment | Owner | Est. cost each |")
    w("|---|---|---|")
    for e in s["equipment"]:
        w(f"| {e['name']} | {e['owner']} | {money(e['cost'])} |")
    w("")
    w("| Tooling | Owner | Est. cost | Lead time |")
    w("|---|---|---|---|")
    for t in s["tooling"]:
        w(f"| {t['name']} | {t['owner']} | {money(t['cost']) if t['cost'] else 'in-house'} | {t['lead']} |")
    w("")
    w(f"**Quality gate:** {s['gate']}")
    w("")
    w("**Supplier considerations:**")
    for c in s["consider"]:
        w(f"- {c}")

(HERE / "production-line.md").write_text("\n".join(out) + "\n")
print("wrote production-line.md;", {v: {k: round(x) for k, x in tot[v].items()} for v in vols})
print({sid: [machines(sid, v) for v in vols] for sid in order})
