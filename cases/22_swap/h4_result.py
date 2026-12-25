"""The swap test: the rule of PREREG.md. python h4_result.py FOLDER [plan]     FOLDER holds r_ARM_GROUP/jets.json; 'plan' replaces the answer by made-up numbers"""
import json, sys, glob, os
import numpy as np

ARMS = "base", "K", "N"
TOP = np.array([.337, .264, .377, .242])          # slopes of the table: K0_L, K0_S, neutrons, hyperons; gluon jets in top pairs
MULTIJET = np.array([.329, .248, .356, .232])     # the same for gluon jets in multijet events
KINDS = {"K": [1, 1, 0, 0], "N": [0, 0, 1, 1], "K0_L in K": [1, 0, 0, 0], "K0_S in K": [0, 1, 0, 0]}


def read(folder):
    rows = {}
    for arm in ARMS:
        for fn in glob.glob(os.path.join(folder, f"r_{arm}_*", "jets.json")):
            for j in json.load(open(fn)):
                rows.setdefault((*j["ev"], round(j["pt"], 3), round(j["eta"], 4)), {})[arm] = j
    out = []
    for key, r in sorted(rows.items()):
        if len(r) < 3 or not 100 < key[3] < 200:
            continue
        resp = [r[a]["corr"] / key[3] if r[a]["corr"] else 0 for a in ARMS]
        if all(.3 < x < 2 for x in resp):
            out.append([key[1] * 10 ** 7 + key[2], key[3], *r["base"]["x"], *resp])
    return np.array(out), sum(1 for k, r in rows.items() if 100 < k[3] < 200)


def fit(t, arm, slopes=TOP, use=(1, 1, 1, 1), keep=None, draws=1000):
    """A and its error; events drawn with replacement"""
    P, D = (t[:, 2:6] * slopes * np.array(use)).sum(1), t[:, 6 + ARMS.index(arm)] - t[:, 6]
    keep = np.ones(len(t), bool) if keep is None else keep
    ev, where = np.unique(t[:, 0], return_inverse=True)
    pd, pp = np.bincount(where[keep], (P * D)[keep], len(ev)), np.bincount(where[keep], (P * P)[keep], len(ev))
    w = np.random.default_rng(4).multinomial(len(ev), np.full(len(ev), 1 / len(ev)), draws)
    return pd.sum() / pp.sum(), ((w @ pd) / (w @ pp)).std()


def verdict(a, e):
    return "CONFIRMED" if abs(a - 1) < 2 * e and e < .25 and a > 4 * e else "WRONG SIZE" if abs(a - 1) >= 3 * e else "UNCLEAR"


if __name__ == "__main__":
    t, n = read(sys.argv[1])
    if sys.argv[2:] == ["plan"]:                  # dry run: the truth is put in by hand, with a spread like the one expected
        g = np.random.default_rng(1)
        t[:, 7] = t[:, 6] + (t[:, 2:6] * TOP * [1, 1, 0, 0]).sum(1) + g.normal(0, .12, len(t))
        t[:, 8] = t[:, 6] + g.normal(0, .12, len(t))
        print("MADE-UP NUMBERS: K is put in as 1, N as 0")
    print(f"{len(t)} of {n} jets of 100 to 200 GeV in {len(np.unique(t[:, 0]))} events have a partner in all three arms")
    for arm in "KN":
        use = np.array(KINDS[arm]); x = (t[:, 2:6] * use).sum(1); D = t[:, 6 + ARMS.index(arm)] - t[:, 6]
        a, e = fit(t, arm, use=use)
        print(f"\n{arm}: A = {a:.3f} +- {e:.3f}   {verdict(a, e)}      mean share {100 * x.mean():.1f}%, spread of D {D.std():.3f}, mean change of the response {100 * D.mean():+.2f} +- {100 * D.std() / len(D) ** .5:.2f}%")
        none = x < .01
        print(f"   check c, share below 1%: mean change {100 * D[none].mean():+.2f} +- {100 * D[none].std() / max(none.sum(), 1) ** .5:.2f}% ({none.sum()} jets)")
        for name, keep in (("share below 15%", x < .15), ("share above 15%", x >= .15)):
            print("   %s: A = %.3f +- %.3f (%d jets)" % (name, *fit(t, arm, use=use, keep=keep), keep.sum()))
        print("   slopes of multijet events: A = %.3f +- %.3f" % fit(t, arm, MULTIJET, use))
    P = [(t[:, 2 + i] * TOP[i]) for i in range(4)]
    for arm, (i, j), names in (("K", (0, 1), ("K0_L", "K0_S")), ("N", (2, 3), ("neutrons", "hyperons"))):      # both kinds at once: two factors
        D = t[:, 6 + ARMS.index(arm)] - t[:, 6]; X = np.stack([P[i], P[j]], 1); ev, where = np.unique(t[:, 0], return_inverse=True)
        solve = lambda w: np.linalg.solve((X * w[:, None]).T @ X, (X * w[:, None]).T @ D)
        g = np.random.default_rng(5); b = np.array([solve(g.multinomial(len(ev), np.full(len(ev), 1 / len(ev)))[where]) for _ in range(300)]).std(0)
        print(f"{arm}, kinds apart: " + ", ".join(f"{n_} {v:.2f} +- {e:.2f}" for n_, v, e in zip(names, solve(np.ones(len(D))), b)))
