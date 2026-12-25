"""The rule of PREREG.md. python h5_result.py FOLDER_H5 [plan]     needs h4_result.py (reading, estimate, rule) next to it or in ../H4_swap; 'plan' replaces the answer by made-up numbers"""
import os, sys
import numpy as np
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), d) for d in (".", "../H4_swap", "../h4")]
from h4_result import read, fit, verdict, ARMS, KINDS

TOP = np.array([.292, .236, .337, .219])          # slopes of the table: K0_L, K0_S, neutrons, hyperons; u, d, s jets in top pairs
MULTIJET = np.array([.235, .199, .270, .176])
SLOPE_ERROR = np.array([.004, .004, .005, .004])
H4 = {"K": (.8808, .0889), "N": (1.0141, .0746)}


def draws(t, n=4000):
    ev, where = np.unique(t[:, 0], return_inverse=True)
    return np.random.default_rng(7).multinomial(len(ev), np.full(len(ev), 1 / len(ev)), n)[:, where].astype(float)


if __name__ == "__main__":
    t, n = read(sys.argv[1])
    if sys.argv[2:] == ["plan"]:
        g = np.random.default_rng(1)
        t[:, 7] = t[:, 6] + (t[:, 2:6] * TOP * [1, 1, 0, 0]).sum(1) + g.normal(0, .12, len(t))
        t[:, 8] = t[:, 6] + g.normal(0, .12, len(t))
        print("MADE-UP NUMBERS: K is put in as 1, N as 0")
    print(f"{len(t)} of {n} quark jets of 100 to 200 GeV in {len(np.unique(t[:, 0]))} events have a partner in all three arms")
    W = draws(t)
    for arm in "KN":
        use = np.array(KINDS[arm]); x = (t[:, 2:6] * use).sum(1); D = t[:, 6 + ARMS.index(arm)] - t[:, 6]; P = (t[:, 2:6] * TOP * use).sum(1)
        a, e = fit(t, arm, TOP, use)
        print(f"\n{arm}: A = {a:.3f} +- {e:.3f}   {verdict(a, e)}      mean share {100 * x.mean():.1f}%, mean change of the response {100 * D.mean():+.2f} +- {100 * D.std() / len(D) ** .5:.2f}%, predicted {100 * P.mean():+.2f}%, scatter of D {D.std():.3f}")
        lo, hi = np.percentile((W @ (P * D)) / (W @ (P * P)), [2.5, 97.5]); print(f"   95% interval {lo:.2f} to {hi:.2f}   {'SHOWN WITHIN 25%' if lo > .75 and hi < 1.25 else 'not shown within 25%'}")
        a4, e4 = H4[arm]; w, w4 = e ** -2, e4 ** -2; m, s = (a * w + a4 * w4) / (w + w4), (w + w4) ** -.5
        print(f"   with H4 ({a4:.2f} +- {e4:.2f}): {m:.3f} +- {s:.3f}, 95% interval {m - 1.96 * s:.2f} to {m + 1.96 * s:.2f}, chi-square of the two {(a - a4) ** 2 / (e * e + e4 * e4):.1f}")
        none = x < .01; print(f"   check c, share below 1%: mean change {100 * D[none].mean():+.2f} +- {100 * D[none].std() / max(none.sum(), 1) ** .5:.2f}% ({none.sum()} jets)")
        sw, sp, sd, spp, spd = W.sum(1), W @ P, W @ D, W @ (P * P), W @ (P * D); slope = (sw * spd - sp * sd) / (sw * spp - sp ** 2); zero = (sd - slope * sp) / sw
        c = np.polyfit(P, D, 1); print(f"   free intercept: A = {c[0]:.3f} +- {slope.std():.3f}, intercept {100 * c[1]:+.2f} +- {100 * zero.std():.2f}%")
        g = np.random.default_rng(9); print(f"   error of A from the slopes of the table: {np.std([fit(t, arm, TOP + g.normal(0, SLOPE_ERROR), use, draws=2)[0] for _ in range(200)]):.3f}")
        for name, keep in (("share below 15%", x < .15), ("share above 15%", x >= .15)):
            print("   %s: A = %.3f +- %.3f" % (name, *fit(t, arm, TOP, use, keep)), f"({keep.sum()} jets, {100 * (P * P)[keep].sum() / (P * P).sum():.0f}% of the weight)")
        print("   slopes of multijet events: A = %.3f +- %.3f" % fit(t, arm, MULTIJET, use))
    q = [t[:, 2 + i] * TOP[i] for i in range(4)]
    for arm, (i, j), names in (("K", (0, 1), ("K0_L", "K0_S")), ("N", (2, 3), ("neutrons", "hyperons"))):
        D = t[:, 6 + ARMS.index(arm)] - t[:, 6]; X = np.stack([q[i], q[j]], 1); solve = lambda w: np.linalg.solve((X * w[:, None]).T @ X, (X * w[:, None]).T @ D)
        print(f"{arm}, kinds apart: " + ", ".join(f"{k} {v:.2f} +- {e:.2f}" for k, v, e in zip(names, solve(np.ones(len(D))), np.std([solve(w) for w in W[:400]], 0))))
