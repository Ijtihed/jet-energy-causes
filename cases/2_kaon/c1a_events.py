"""C1a: writes hand-made events as HepMC text. One B0 per event, decaying at radius r to K0 pi+ pi- (details in PREREG.md).
Usage: c1a_events.py OUTDIR NREPEAT NFILES     writes ev_K.hepmc and cases.json. Units GeV and mm."""
import json, math, sys
M = {511: 5.27966, 421: 1.86484, 311: 0.497611, 310: 0.497611, 130: 0.497611, 211: 0.13957, 321: 0.493677, 2212: 0.938272}
ETA, PT = 0.3, 60.0
def three(mass, m):
    """momenta of three particles at 120 degrees in the rest frame of a particle of given mass, first one along x (transverse to the flight)"""
    lo, hi = 0.0, mass
    for _ in range(80):
        p = (lo + hi) / 2; lo, hi = (p, hi) if sum(math.sqrt(p * p + a * a) for a in m) < mass else (lo, p)
    return [(p * math.cos(2 * math.pi * k / 3), p * math.sin(2 * math.pi * k / 3), 0.0) for k in range(3)]
def boost(v, m, P, mass):
    """v from the rest frame into the frame where the parent has momentum P (axis along P)"""
    pm = math.sqrt(sum(c * c for c in P)); n = [c / pm for c in P]; a = [-n[1], n[0], 0.0]; an = math.hypot(*a[:2]); a = [c / an for c in a]; b = [n[1] * a[2] - n[2] * a[1], n[2] * a[0] - n[0] * a[2], n[0] * a[1] - n[1] * a[0]]
    E = math.sqrt(sum(c * c for c in v) + m * m); g = math.sqrt(pm * pm + mass * mass) / mass; bg = pm / mass; pl = g * v[2] + bg * E
    return [v[0] * a[i] + v[1] * b[i] + pl * n[i] for i in range(3)]
def event(num, r_cm, status, child, kind):
    phi = 0.7 + 0.31 * (num % 100); P = [PT * math.cos(phi), PT * math.sin(phi), PT * math.sinh(ETA)]; parts, verts = [], []
    def vert(pos, inc, out): verts.append((pos, inc, out)); return len(verts) - 1
    def part(pid, p, st): parts.append([pid, p, st, 0]); return len(parts) - 1
    def at(p, m, start, rad):
        """point at transverse distance rad (mm) from the start point along p, with the flight time"""
        pt = math.hypot(p[0], p[1]); f = rad / pt; E = math.sqrt(sum(c * c for c in p) + m * m); return (start[0] + f * p[0], start[1] + f * p[1], start[2] + f * p[2], start[3] + f * E)
    b1 = part(2212, [0, 0, 6500.0], 4); b2 = part(2212, [0, 0, -6500.0], 4); O = (0.0, 0.0, 0.0, 0.0)
    def kaon(p, where, st, ch):
        if ch == 321: return part(321, p, 1)
        k = part(311, p, st); c = part(ch, p, 1); vert(where, [k], [c]); return k
    if kind == "K0 at origin":
        k = part(311, [c / 3 for c in P], status); c = part(child, [c / 3 for c in P], 1); vert(O, [b1, b2], [k]); vert(O, [k], [c])
    else:
        B = part(511, P, 2); vert(O, [b1, b2], [B]); d1 = at(P, M[511], O, 10 * r_cm)
        if kind == "through D0":
            q = [boost(v, m, P, M[511]) for v, m in zip(three(M[511], (M[421], M[211], M[211])), (M[421], M[211], M[211]))]; D = part(421, q[0], 2); vert(d1, [B], [D, part(211, q[1], 1), part(-211, q[2], 1)])
            d2 = at(q[0], M[421], d1, 5.0); s = [boost(v, m, q[0], M[421]) for v, m in zip(three(M[421], (M[311], M[211], M[211])), (M[311], M[211], M[211]))]; k = part(311, s[0], status); c = part(child, s[0], 1); vert(d2, [D], [k, part(211, s[1], 1), part(-211, s[2], 1)]); vert(d2, [k], [c])
        else:
            m0 = M[321] if child == 321 else M[311]; q = [boost(v, m, P, M[511]) for v, m in zip(three(M[511], (m0, M[211], M[211])), (m0, M[211], M[211]))]
            if child == 321: k = part(321, q[0], 1)
            else: k = part(311, q[0], status); c = part(child, q[0], 1)
            vert(d1, [B], [k, part(211, q[1], 1), part(-211, q[2], 1)])
            if child != 321: vert(d1, [k], [c])
    end = {i: -(n + 1) for n, (_, inc, _) in enumerate(verts) for i in inc}; L = [f"E {num} -1 -1 -1 -1 0 -1 {len(verts)} 1 2 0 1 1.0", 'N 1 "0"', "U GEV MM"]
    def line(i): pid, p, st, _ = parts[i]; m = M[abs(pid)]; E = math.sqrt(sum(c * c for c in p) + m * m); return f"P {i + 1} {pid} {p[0]:.12e} {p[1]:.12e} {p[2]:.12e} {E:.12e} {m:.9e} {st} 0 0 {end.get(i, 0)} 0"
    for n, (pos, inc, out) in enumerate(verts):
        orphan = inc if n == 0 else []; L.append(f"V {-(n + 1)} 0 {pos[0]:.12e} {pos[1]:.12e} {pos[2]:.12e} {pos[3]:.12e} {len(orphan)} {len(out)} 0"); L += [line(i) for i in orphan + out]
    k3 = parts[k][1]; return "\n".join(L) + "\n", math.sqrt(sum(c * c for c in k3))
if __name__ == "__main__":
    out, rep, nf = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); C = [dict(kind="direct", r=r, status=s, child=c) for r in (1.0, 2.0, 2.8, 3.0, 4.0, 8.0) for s in (2, 11) for c in (310, 130)]
    C += [dict(kind="K+ instead", r=r, status=1, child=321) for r in (1.0, 2.0, 2.8, 3.0, 4.0, 8.0)] + [dict(kind="K0 at origin", r=0.0, status=11, child=c) for c in (310, 130)] + [dict(kind="through D0", r=r, status=s, child=c) for r in (2.0, 4.0) for s in (2, 11) for c in (310, 130)]
    F = [open(f"{out}/ev_{i}.hepmc", "w") for i in range(nf)]; [f.write("\nHepMC::Version 2.06.07\nHepMC::IO_GenEvent-START_EVENT_LISTING\n") for f in F]
    for i, c in enumerate(C):
        for j in range(rep): t, c["p"] = event(100 * (i + 1) + j, c["r"], c["status"], c["child"], c["kind"]); F[j % nf].write(t)
    [(f.write("HepMC::IO_GenEvent-END_EVENT_LISTING\n\n"), f.close()) for f in F]; json.dump(C, open(f"{out}/cases.json", "w"), indent=1); print(len(C), "cases,", len(C) * rep, "events")
