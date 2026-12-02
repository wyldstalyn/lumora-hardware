#!/usr/bin/env python3
"""Generate concept STL meshes for the Lumora Core system.

Pure standard library: no numpy, no CAD kernel. Each part is built from
revolved (lathe) profiles, helical thread ridges and simple boxes. Parts made
of several bodies overlap slightly; slicers merge them on import.

These are CONCEPT / looks-like models for visual review and fit checks.
They are not production CAD. Thread data for anything other than the
63-400 closure is a placeholder until measured on real bottles.

Usage:  python3 generate_stl.py [output_dir]
"""
import math
import os
import struct
import sys

SEG = 128  # facets around the axis


def orient(tris):
    """Flip a closed body's winding so its normals point outward."""
    v = 0.0
    for a, b, c in tris:
        v += (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0])
              + a[2] * (b[0] * c[1] - b[1] * c[0]))
    return [tuple(reversed(t)) for t in tris] if v < 0 else tris


# ---------------------------------------------------------------- primitives
def lathe(profile, seg=SEG):
    """Revolve a closed (r, z) polygon about the Z axis.

    profile must be counter-clockwise in the r-z plane (r to the right,
    z up). Points with r == 0 are allowed and produce no degenerate faces.
    """
    tris = []
    n = len(profile)
    for i in range(n):
        r1, z1 = profile[i]
        r2, z2 = profile[(i + 1) % n]
        for s in range(seg):
            a0 = 2 * math.pi * s / seg
            a1 = 2 * math.pi * (s + 1) / seg
            p1 = (r1 * math.cos(a0), r1 * math.sin(a0), z1)
            p2 = (r2 * math.cos(a0), r2 * math.sin(a0), z2)
            p3 = (r2 * math.cos(a1), r2 * math.sin(a1), z2)
            p4 = (r1 * math.cos(a1), r1 * math.sin(a1), z1)
            if r2 > 0:
                tris.append((p1, p2, p3))
            if r1 > 0:
                tris.append((p1, p3, p4))
    return orient(tris)


def helix_ridge(r_root, depth, width, pitch, turns, z0, inward, seg_per_turn=96):
    """Triangular thread ridge swept along a helix.

    inward=True points the crest toward the axis (internal / cap thread).
    """
    crest = r_root - depth if inward else r_root + depth
    steps = int(seg_per_turn * turns)
    # cross-section in local (r, dz): root bottom, root top, crest
    sec = [(r_root, -width / 2), (r_root, width / 2), (crest, 0.0)]
    rings = []
    for k in range(steps + 1):
        t = k / seg_per_turn
        a = 2 * math.pi * t
        zc = z0 + pitch * t
        # taper the ridge in/out over the first and last 1/8 turn
        fade = min(1.0, t / 0.125, (turns - t) / 0.125)
        ring = []
        for r, dz in sec:
            rr = r_root + (r - r_root) * fade
            ring.append((rr * math.cos(a), rr * math.sin(a), zc + dz))
        rings.append(ring)
    tris = []
    for k in range(steps):
        A, B = rings[k], rings[k + 1]
        for j in range(3):
            j2 = (j + 1) % 3
            tris.append((A[j], B[j], B[j2]))
            tris.append((A[j], B[j2], A[j2]))
    tris.append(tuple(reversed(rings[0])))
    tris.append(tuple(rings[-1]))
    return orient(tris)


def box(cx, cy, z0, sx, sy, sz, rot=0.0):
    """Axis-aligned box rotated by rot radians about Z through the origin."""
    xs = (cx - sx / 2, cx + sx / 2)
    ys = (cy - sy / 2, cy + sy / 2)
    zs = (z0, z0 + sz)
    c, s = math.cos(rot), math.sin(rot)

    def P(i, j, k):
        x, y = xs[i], ys[j]
        return (x * c - y * s, x * s + y * c, zs[k])

    v = {(i, j, k): P(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)}
    faces = [
        [(0, 0, 0), (0, 1, 0), (1, 1, 0), (1, 0, 0)],  # bottom
        [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)],  # top
        [(0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)],
        [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)],
        [(1, 1, 0), (0, 1, 0), (0, 1, 1), (1, 1, 1)],
        [(0, 1, 0), (0, 0, 0), (0, 0, 1), (0, 1, 1)],
    ]
    tris = []
    for f in faces:
        a, b, cc, d = (v[k] for k in f)
        tris += [(a, b, cc), (a, cc, d)]
    return orient(tris)


def rounded_disc(r, h, fillet, z0=0.0, steps=8):
    """Solid cylinder with filleted top and bottom edges, CCW profile."""
    prof = [(0, z0)]
    for i in range(steps + 1):  # bottom fillet
        a = -math.pi / 2 + (math.pi / 2) * i / steps
        prof.append((r - fillet + fillet * math.cos(a), z0 + fillet + fillet * math.sin(a)))
    for i in range(steps + 1):  # top fillet
        a = (math.pi / 2) * i / steps
        prof.append((r - fillet + fillet * math.cos(a), z0 + h - fillet + fillet * math.sin(a)))
    prof.append((0, z0 + h))
    return prof


# ---------------------------------------------------------------- output
def write_stl(path, tris, name):
    def sub(a, b):
        return (a[0] - b[0], a[1] - b[1], a[2] - b[2])

    def cross(a, b):
        return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])

    with open(path, "wb") as f:
        header = ("Lumora concept part: " + name).encode()[:80]
        f.write(header.ljust(80, b" "))
        f.write(struct.pack("<I", len(tris)))
        for t in tris:
            n = cross(sub(t[1], t[0]), sub(t[2], t[0]))
            ln = math.sqrt(sum(c * c for c in n)) or 1.0
            f.write(struct.pack("<3f", *(c / ln for c in n)))
            for p in t:
                f.write(struct.pack("<3f", *p))
            f.write(b"\0\0")
    return len(tris)


# ---------------------------------------------------------------- parts (mm)
CORE_D, CORE_H = 44.0, 16.0
CLEAR = 0.3  # radial clearance around the Core in docks


def core():
    """Sealed puck: filleted stainless shell with a shallow window recess each face."""
    R, H, f = CORE_D / 2, CORE_H, 3.0
    win_r, rec = 11.0, 0.8
    prof = [(0, rec), (win_r, rec), (win_r, 0)]
    steps = 8
    for i in range(steps + 1):
        a = -math.pi / 2 + (math.pi / 2) * i / steps
        prof.append((R - f + f * math.cos(a), f + f * math.sin(a)))
    for i in range(steps + 1):
        a = (math.pi / 2) * i / steps
        prof.append((R - f + f * math.cos(a), H - f + f * math.sin(a)))
    prof += [(win_r, H), (win_r, H - rec), (0, H - rec)]
    return lathe(prof)


def collar_63_400():
    """Screw cap for a 63-400 neck finish (e.g. Nalgene wide mouth).

    The Core drops into a pocket from the top; its lower window looks into
    the bottle through a 24 mm aperture. A magnet pocket (6 x 2 mm) sits in
    the pocket floor for the lid-closed interlock.
    """
    T = 63.0                 # thread OD of the neck (63-400)
    bore_r = T / 2 + 0.6     # inside wall of the cap skirt
    outer_r = 36.0
    skirt_h = 16.0
    floor_t = 2.4
    pocket_r = CORE_D / 2 + CLEAR
    pocket_h = CORE_H - 1.0  # Core sits 1 mm proud for an easy grip
    ap_r = 12.0
    top = skirt_h + floor_t + pocket_h
    prof = [
        (bore_r, 0), (outer_r, 0), (outer_r, top), (pocket_r + 2.0, top),
        (pocket_r, top - 1.0),            # lead-in chamfer
        (pocket_r, skirt_h + floor_t),
        (ap_r, skirt_h + floor_t), (ap_r, skirt_h), (bore_r, skirt_h),
    ]
    # gasket land is the underside of the floor between bore_r and ap_r
    tris = lathe(prof)
    pitch = 25.4 / 6        # 6 threads per inch for 63-400
    tris += helix_ridge(bore_r + 0.2, 1.5, 2.2, pitch, 1.4, 3.0, inward=True)
    # grip knurl: 36 shallow ribs on the outside
    for i in range(36):
        a = 2 * math.pi * i / 36
        tris += box(outer_r + 0.35, 0, 1.0, 1.2, 1.4, top - 2.0, rot=a)
    return tris


def drop_cage():
    """Weighted cage that holds the Core face-up at the bottom of a bottle.

    Base disc carries a 30 x 4 mm stainless weight in a pocket (separate
    part, not modelled). Six ribs and a top lip retain the Core; the Core
    snaps past the lip.
    """
    base_r, base_h = 26.0, 4.0
    seat_r = CORE_D / 2 + CLEAR
    tris = lathe([(0, 0), (base_r, 0), (base_r, base_h), (seat_r, base_h),
                  (seat_r, base_h - 1.0), (0, base_h - 1.0)])
    rib_h = CORE_H + 1.0
    for i in range(6):
        a = 2 * math.pi * i / 6
        tris += box(seat_r + 1.3, 0, base_h - 0.5, 2.6, 4.0, rib_h + 0.5, rot=a)
    lip_z = base_h + rib_h - 1.2
    tris += lathe([(seat_r - 1.6, lip_z), (base_r, lip_z), (base_r, lip_z + 2.0),
                   (seat_r - 1.6, lip_z + 2.0)])
    return tris


def charging_pad():
    """Qi pad with a locating recess for the Core and a cable notch."""
    R, H = 40.0, 8.0
    rec_r, rec_d = CORE_D / 2 + 0.8, 1.6
    prof = rounded_disc(R, H, 2.0)
    # carve the recess by replacing the top run
    prof = [p for p in prof if not (p[0] == 0 and p[1] == H)]
    prof += [(rec_r, H), (rec_r, H - rec_d), (0, H - rec_d)]
    tris = lathe(prof)
    tris += box(R - 4, 0, 0, 8.0, 10.0, 3.0)  # USB-C boss
    return tris


def assembly_lid():
    """Collar with a Core seated in it, for renders and fit review."""
    tris = collar_63_400()
    z = 16.0 + 2.4
    tris += [tuple((x, y, zz + z) for x, y, zz in t) for t in core()]
    return tris


PARTS = {
    "lumora-core": core,
    "lumora-collar-63-400": collar_63_400,
    "lumora-drop-cage": drop_cage,
    "lumora-charging-pad": charging_pad,
    "lumora-assembly-lid": assembly_lid,
}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "stl")
    os.makedirs(out, exist_ok=True)
    for name, fn in PARTS.items():
        n = write_stl(os.path.join(out, name + ".stl"), fn(), name)
        print(f"{name}.stl  {n} triangles")
