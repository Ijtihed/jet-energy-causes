"""Fixed pipeline for the planted-cause pairs, and the scoring used for every solver.

python -m jetscope.bench solve OUTDIR w01 ANSWERS.json      no agent: scan, split, then follow-up simulations by a fixed rule
python -m jetscope.bench score OUTDIR ANSWERS_DIR           compares ANSWERS_DIR/w*.json with the sealed truth

An answer: {"faults": [{"species": 421, "final": false, "beyond_cm": 0.0, "size": 0.35, "error": 0.05}], "content": {"size": -0.6, "error": 0.05},
"hidden_content": "n" or null, "other": {"what": "...", "size": 0.2, "error": 0.05} or null, "unexplained": {"size": 0.0, "error": 0.09}, "cannot_tell": false}
All sizes in percent of the mean response, A minus B.
"""
import glob
import json
import os
import sys

import numpy as np

from .compare import analyse
from .scan import BLOCKS, Sums, number
from .table import load
from .worlds import probe, truth_file

JET_COLUMNS = ("gen_eta", "gen_phi", "gen_isolation", "area")


def regions(a, b, content):
    """Largest spread of the unexplained rest over fifths of each jet-level column: (pull, column, edges, rest per fifth, errors)."""
    A, B = Sums(a, a.content), Sums(b, b.content)
    s = B.slopes(content)[0]
    out = []
    for c in JET_COLUMNS:
        if c not in a.extra:
            continue
        xa, xb = np.abs(a.extra[c]), np.abs(b.extra[c])
        edges = np.unique(np.quantile(xb, [0.2, 0.4, 0.6, 0.8]))
        ka, kb = np.digitize(xa, edges), np.digitize(xb, edges)
        rest = np.zeros((2, BLOCKS, len(edges) + 1)), np.zeros((2, BLOCKS, len(edges) + 1))
        for (t, k), r in zip(((a, ka), (b, kb)), rest):
            y = t.response - t.content[:, content] @ s
            np.add.at(r[0], (t.block, k), y), np.add.at(r[1], (t.block, k), 1)
        view = lambda r, i=None: (r[0].sum(0) if i is None else r[0].sum(0) - r[0][i]) / (r[1].sum(0) if i is None else r[1].sum(0) - r[1][i])
        d = view(rest[0]) - view(rest[1])
        e = np.sqrt(sum((BLOCKS - 1) / BLOCKS * ((np.array([view(r, i) for i in range(BLOCKS)]) - view(r)) ** 2).sum(0) for r in rest))
        w = 1 / e**2
        mean = (d * w).sum() / w.sum()
        chi = ((d - mean) ** 2 * w).sum()
        out.append(((chi - len(d) + 1) / np.sqrt(2 * (len(d) - 1)), c, edges.tolist(), (100 * d).tolist(), (100 * e).tolist()))
    return sorted(out, reverse=True)


def ask(out, name, *args, **kw):
    r = probe(out, name, *args, **kw)
    value = [v for k, v in r.items() if k.startswith("mean")][0]
    return value, r.get("error"), r["cost"]


def final_suspects(a, b):
    """Particles that reach the detector, ordered by how much their slope differs between the samples."""
    A, B = Sums(a, a.content), Sums(b, b.content)
    use = list(range(a.content.shape[1]))
    sa, sb = A.slopes(use), B.slopes(use)
    pull = [abs(number(sa[:, i] - sb[0, i], sa[0, i] - sb[:, i]).pull) for i in use]
    order = [("K0_L", 130, 0), ("n", 2112, 2), ("p", 2212, 3), ("Lambda", 3122, 4), ("K+-", 321, 5), ("photon", 22, 6)]
    return sorted(((pull[i], name, s) for name, s, i in order), reverse=True)


def solve(out, name):
    a, b = (load(f"{out}/{name}/{s}", None, (0, 1e9), leptons=2) for s in "ab")
    r = analyse(a, b)
    answer = {"faults": [], "hidden_content": None, "other": None, "cannot_tell": False, "cost": 0, "log": []}
    total, content = r["split"][0], r["split"][1]
    size = lambda: sum(f["size"] for f in answer["faults"])

    def rerun(label, species, beyond, final):
        v, e, c = ask(out, name, "rerun", species, beyond * 0.9, final)
        answer["cost"] += c
        answer["log"].append(f"suspect {label} beyond {beyond:.2f} cm: rerun {v:+.2f} +- {e:.2f}")
        if abs(v) > 3 * e:
            answer["faults"].append({"species": species, "final": final, "beyond_cm": beyond, "size": v, "error": e})

    for f in r["found"]:
        rerun(f["name"], f["species"], f["beyond_cm"], False)
    error = float(np.hypot(np.hypot(100 * r["split"][-1][1], 10 * content[0]), 0.042 * np.sqrt(len(answer["faults"]))))     # 10% of the content part: experiment E0
    rest = lambda: 100 * (total[0] - content[0]) - size()
    place = regions(a, b, list(range(a.content.shape[1])))
    answer["regions"] = place[0]
    if abs(rest()) > 3 * error or place[0][0] > 5:
        v, e, c = ask(out, name, "rerun-all")
        answer["cost"] += c
        answer["log"].append(f"rest {rest():+.2f} +- {error:.2f}: rerun of everything {v:+.2f} +- {e:.2f}")
        for pull, label, species in final_suspects(a, b):
            if abs(v - size()) < 3 * e * np.sqrt(1 + len(answer["faults"])):
                break
            rerun(label, species, 0.0, True)
        left = v - size()
        if abs(left) > 3 * e * np.sqrt(1 + len(answer["faults"])):
            answer["faults"].append({"species": None, "final": None, "beyond_cm": None, "size": left, "error": e})
        if abs(rest()) > 3 * error or place[0][0] > 5:
            if place[0][0] > 5:
                answer["other"] = {"what": place[0][1], "size": rest(), "error": error}
            else:
                shares, _, c = ask(out, name, "full-list")
                answer["cost"] += c
                tables = {"n": 2112, "Lambda": 3122, "K0_L": 130, "p": 2212, "K+-": 321, "photon": 22}
                hidden = [n for n, s in tables.items() if not (a.particle["id"] == s).any() and abs(shares[n][0] - shares[n][1]) > 0.15]
                answer["hidden_content"] = hidden[0] if hidden else None
                answer["cannot_tell"] = not hidden
    answer["content"] = {"size": 100 * content[0], "error": float(np.hypot(100 * content[1], 10 * content[0]))}
    explained = size() + (rest() if answer["other"] or answer["hidden_content"] else 0)
    answer["total"] = {"size": 100 * total[0], "error": 100 * total[1]}
    answer["unexplained"] = {"size": answer["total"]["size"] - answer["content"]["size"] - explained, "error": error}
    return answer


def judge(truth, x):
    """Marks for one pair."""
    real = [c for c in truth["causes"] if c["type"] == "fault"]
    moved = [c for c in truth["causes"] if c["type"] == "content" and c["name"] not in truth["hidden"]]
    claimed = [f for f in x["faults"] if f.get("species") is not None]
    names = {c["species"] for c in real}
    good = [f for f in claimed if f["species"] in names]
    size = [next(c for c in real if c["species"] == f["species"])["size"] * 100 for f in good]
    other = [c for c in truth["causes"] if c["type"] in ("other", "selection")]
    hidden = [c for c in truth["causes"] if c["name"] in truth["hidden"]]
    marks = {
        "kind": truth["kind"],
        "false accusations": len(claimed) - len(good) + sum(1 for f in x["faults"] if f.get("species") is None and not real),
        "faults": len(real), "found": len({f["species"] for f in good}),
        "size within 2 errors": sum(abs(f["size"] - s) < 2 * np.hypot(f["error"], 0.03) for f, s in zip(good, size)),
        "content truth": 100 * sum(c["size"] for c in moved), "content": x["content"]["size"], "content error": x["content"]["error"],
        "other": len(other), "other found": int(bool(other) and x.get("other") is not None), "other false": int(not other and x.get("other") is not None),
        "hidden": len(truth["hidden"]), "hidden found": int(bool(hidden) and x.get("hidden_content") == truth["hidden"][0]),
        "cannot tell": bool(x.get("cannot_tell")), "cost": x.get("cost", 0),
    }
    words = {"jets beyond": ("eta",), "jets with": ("isol", "neigh", "near", "another jet"), "low-respo": ("select", "lost", "low-response", "low response", "missing jets")}
    said = str((x.get("other") or {}).get("what", "")).lower()
    marks["other found"] = int(any(w in said for c in other for k, v in words.items() if c["name"].startswith(k) for w in v))
    pull = abs(marks["content"] - marks["content truth"]) / np.hypot(marks["content error"], 0.03)
    marks["fully right"] = int(marks["false accusations"] == 0 and marks["found"] == marks["faults"] == marks["size within 2 errors"] and marks["other found"] == marks["other"] and not marks["other false"] and marks["hidden found"] == marks["hidden"] and pull < 2)
    return marks


def main():
    if sys.argv[1] == "solve":
        out, name, path = sys.argv[2:5]
        os.environ["WHO"] = "pipeline"
        answer = solve(out, name)
        json.dump(answer, open(path, "w"), indent=1)
        print(name, json.dumps(answer))
        return
    truth = json.load(open(truth_file(sys.argv[2])))
    rows = {os.path.basename(p)[:3]: judge(truth[os.path.basename(p)[:3]], json.load(open(p))) for p in sorted(glob.glob(f"{sys.argv[3]}/w*.json"))}
    for name, r in rows.items():
        print(name, "; ".join(f"{k} {v:+.2f}" if isinstance(v, float) else f"{k} {v}" for k, v in r.items()))
    add = lambda k: sum(r[k] for r in rows.values())
    pull = [(r["content"] - r["content truth"]) / np.hypot(r["content error"], 0.03) for r in rows.values()]
    print(f"\npairs {len(rows)}; fully right {add('fully right')}; pairs with a false accusation {sum(r['false accusations'] > 0 for r in rows.values())}; faults found {add('found')} of {add('faults')}, size right {add('size within 2 errors')}; "
          f"other causes found {add('other found')} of {add('other')}, invented {add('other false')}; hidden species named {add('hidden found')} of {add('hidden')}; "
          f"content part within 2 errors {sum(abs(p) < 2 for p in pull)} of {len(pull)}; cost {add('cost')}")


if __name__ == "__main__":
    main()
