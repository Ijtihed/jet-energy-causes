"""python -m jetscope check                recomputes the claims of claims.json, the table of causes and the numbers on the page from tables/, and looks up the numbers in the texts
python -m jetscope check-text FILE...   only the last part, for any text: is every "a ± b" in it a number of this project?"""
import csv
import hashlib
import json
import os
import re
import sys

import numpy as np

from . import causes, causes_v1, comparisons, evidence, flavours, gluons, kaons, older, settings, stored, swap, thesis, worth


def value(path):
    """'budget tt5 rest' -> (value, error)"""
    name, *a = path.split()
    if name == "budget":
        return stored.budget(a[0], a[2].replace("_", " ") if len(a) > 2 else "all ten")[a[1].replace("_", " ")]
    if name == "flavour":                # 'flavour tt 5 55 50-300 difference rest'
        v, e = flavours.compare(a[0], int(a[1]), terms=a[2], momentum=a[3])
        i = ("flavour", "reference", "difference").index(a[4]), flavours.NAMES.index(a[5])
        return v[i], e[i]
    if name == "cms":                    # 'cms hi 300-500 with'
        return flavours.cms_quantity(a[0], a[1])[("with", "removed", "clean").index(a[2])]
    if name == "reference":
        return flavours.reference(a[0])
    if name == "gluon":                  # tables of gluons.py
        kind, *b = a
        if kind == "split":              # 'gluon split 100-200 gluon total'
            v, e = gluons.split(b[0])
            i = ("gluon", "quark", "difference").index(b[1]), flavours.NAMES.index(b[2])
            return v[i], e[i]
        if kind == "z":
            return gluons.relative_to_z(b[0])[:2]
        if kind in ("content", "pure"):  # 'gluon content 21 kaons', 'gluon pure T P G proton'
            v, e = gluons.content(int(b[0])) if kind == "content" else gluons.pure(*b[:3])
            i = {**{n: k for k, n in enumerate(list(gluons.GROUPS) + ["sum"])}, "charged_kaon": 9, "proton": 7}[b[-1]]
            return v[i], e[i]
        if kind == "formula":            # 'gluon formula 100-200 gluon kaons'
            v, e = gluons.cms_formula(b[0])
            i = ("alone", "reference", "gluon", "b").index(b[1]), gluons.PARTS.index(b[2])
            return v[i], e[i]
        if kind == "lep":
            return gluons.lep(b[0])[b[1], b[2]]
        if kind == "b":                  # 'gluon b tt 100-200 with'
            return gluons.b_formula(b[0], b[1])[b[2] == "removed"]
        if kind == "corrected":
            return gluons.with_lep_rates()[b[0]][1], 0.0
    if name == "cause":                  # 'cause hi 5 300-500 without'
        v, e = causes.row(a[0], int(a[1]), a[2])
        return v[causes.COLUMNS.index(a[3])], e[causes.COLUMNS.index(a[3])]
    if name == "zero":                   # 'zero open': the row of the reference, split like the others
        r, e = causes.result()[2]
        return r[causes.COLUMNS.index(a[0])], e[causes.COLUMNS.index(a[0])]
    if name == "chi2":                   # 'chi2 open probability'
        return causes.consistent(a[0])[2 if a[1] == "probability" else 0], 0.0
    if name == "older":                  # 'older pythia6 difference total', 'older pythia6 difference total 100-200'
        v, e = older.result(a[0], *a[3:])
        i = ("gluon", "quark", "difference").index(a[1]), ("total", "kaons").index(a[2])
        return v[i], e[i]
    if name == "worth":                  # 'worth kaons', 'worth b_baryons apart', 'worth stays S'
        if a[0] == "stays":
            return worth.stays(a[1])
        apart, e, w = worth.rows()[a[0]]
        return (apart, e) if a[1:] else (w, 0.0)
    if name == "cause1":                 # the first version of the table
        v, e = causes_v1.row(a[0], int(a[1]), a[2])
        return v[causes_v1.PARTS.index(a[3])], e[causes_v1.PARTS.index(a[3])]
    if name == "copies":                 # 'copies hi 5 300-500': response added by hadrons other than kaons that are simulated twice, percent
        n, cells = flavours.other_copies(a[0], int(a[1])), list(flavours.MOMENTUM[a[2]])
        part = lambda x: 100 * flavours.copy_part(x[cells], x[cells, 0] / x[cells, 0].sum())
        v, e = gluons.jackknife(part, n)
        return v, np.hypot(e, flavours.COPY_ERROR * v)
    if name == "thesis":                 # 'thesis A all share'
        v, e = thesis.result(a[0], a[1])
        i = thesis.NAMES.index(a[2])
        scale = 1 if a[2] == "share" else 100
        return scale * v[i], scale * e[i]
    if name == "setting":                # tables of settings.py: 'setting lep S uds K', 'setting pure S T G-U sum', 'setting b N light'
        if a[0] == "lep":
            return settings.lep(a[1])[a[2], a[3]]
        if a[0] == "kaons":              # 'setting kaons S', 'setting kaons herwig tl'
            return settings.kaons_gluon_over_quark(" ".join(a[1:]))
        if a[0] == "pure":
            v, e = settings.pure(*a[1:4])
            i = ("kaons", "nucleons", "other", "sum").index(a[4])
        else:
            v, e = settings.b_and_light(a[1])
            i = ("b", "light", "difference", "far").index(a[2])
        return v[i], e[i]
    if name == "kaons":                  # 'kaons soft apart_G', 'kaons pure S G hard'
        if a[0] in ("modern", "expected"):      # 'kaons modern S'
            return getattr(kaons, a[0])(a[1]), 0.0
        return kaons.pure(*a[1:]) if a[0] == "pure" else kaons.rehearsal(a[0])[a[1]]
    if name == "nanoaod":                # 'nanoaod top_pairs b 50 100', 'nanoaod chi2', 'nanoaod z gluon 100 200'
        m = comparisons.nanoaod()
        if a[0] in ("chi2", "probability", "worst"):
            return m.result(show=False)[("chi2", "probability", "worst").index(a[0]) + 1], 0.0
        v, e = m.new("top pairs" if a[0] == "z" else a[0].replace("_", " "), a[1], int(a[2]), int(a[3]))
        zero, e_zero = flavours.reference() if a[0] == "z" else (0.0, 0.0)
        return v - zero, float(np.hypot(e, e_zero))
    if name == "files2018":              # 'files2018 herwig7' the chi-square, 'files2018 herwig7 0' the first of its five numbers
        if a[1:2] == ["error"]:          # 'files2018 herwig7 error 1.0': the chi-square with another assumed error of the files
            return comparisons.chi2(a[0], float(a[2]))[0], 0.0
        return comparisons.pairs()[a[0]][int(a[1])] if a[1:] else (comparisons.chi2(a[0])[0], 0.0)
    if name == "swap":                   # 'swap K', 'swap K high', 'swap N all gl', 'swap untouched K', 'swap jets'
        if a[0] == "jets":
            return len(stored.table("swap")["jets"]), 0.0
        return swap.untouched(a[1]) if a[0] == "untouched" else swap.result(*a)
    if name == "slope":
        return stored.far_kaon_slope(a[0])
    if name == "b_baryons":
        v, e = stored.b_baryons(a[0])
        return v[int(a[1])], e[int(a[1])]
    if name == "light_kaons":
        v, e = stored.light_jets_with_measured_kaons()
        return v[int(a[0])], e[int(a[0])]
    if name == "data":
        return stored.collision_data(*a)
    if name == "same_events":
        v, e, _ = stored.same_events()
        return v[int(a[0])], e[int(a[0])]
    if name == "same_events_others":     # 0 kaons, 1 other hadrons
        v, e, _ = stored.same_events_others()
        return v[int(a[0])], e[int(a[0])]
    if name == "benchmark":
        return stored.benchmark(a[0], a[1])[int(a[2])], 0.0
    if name == "small_test":             # 'small_test agent found'
        return stored.small_test(a[0])[a[1]], 0.0
    if name == "unlisted":
        return stored.unlisted(a[0], *a[2:])[a[1].replace("_", " ")], 0.0
    raise SystemExit("unknown path " + path)


TEXTS = ("README.md", "PROPOSAL.md", "PLAN.md", "VERIFICATION.md", "DETAILS.md", "COMPARISONS.md", "HOW_IT_WAS_CHECKED.md", "page/index.html")


def known_pairs():
    """Every (value, error) this project stands for, as they look when rounded: claims and table of causes. With their signs."""
    claims = json.load(open(os.path.join(stored.HERE, "claims.json"), encoding="utf8"))["claims"]
    pairs = {(round(c["value"], d), round(c["error"], d)) for c in claims if c.get("error") for d in (1, 2, 3)}
    pairs |= {(round(100 * c["value"], d), round(100 * c["error"], d)) for c in claims if c.get("error") and c["unit"] == "fraction" for d in (0, 1)}
    value, error = causes.result()[0], causes.errors()
    zero, zero_error = causes.result()[2]
    pairs |= {(round(float(v), d), round(float(e), d)) for v, e in zip([*value.ravel(), *zero], [*error.ravel(), *zero_error]) for d in (1, 2)}
    return pairs


def check_text(path, pairs):
    """Numbers of the form 'a ± b' in a text that are not a number of this project. A sign in the text must be the right one."""
    text = open(path, encoding="utf8").read()
    text = re.sub(r"const ROWS = .*?/\* end \*/", "", text, flags=re.S)
    found = re.findall(r"([+\-\u2212]?)(\d+(?:\.\d+)?)\s*±\s*(\d+(?:\.\d+)?)", text)
    signs = {"+": (1,), "-": (-1,), "\u2212": (-1,), "": (1, -1)}
    return len(found), [f"{s}{a} ± {b}" for s, a, b in found if not any((k * float(a), float(b)) in pairs for k in signs[s])]


def main():
    if sys.argv[1:2] == ["check-text"] and len(sys.argv) > 2:
        pairs, bad = known_pairs(), 0
        for path in sys.argv[2:]:
            n, unknown = check_text(path, pairs)
            bad += len(unknown)
            print(f"{path}: {n} numbers with an error, {len(unknown)} not known{': ' + '; '.join(unknown) if unknown else ''}")
        raise SystemExit(int(bad > 0))
    if sys.argv[1:] != ["check"]:
        raise SystemExit(__doc__)
    claims = json.load(open(os.path.join(stored.HERE, "claims.json"), encoding="utf8"))["claims"]
    wrong = 0
    for line in open(os.path.join(stored.HERE, "tables", "SHA256SUMS")):      # a changed table is noticed even where no claim moves
        digest, name = line.split()
        if hashlib.sha256(open(os.path.join(stored.HERE, "tables", name), "rb").read()).hexdigest() != digest:
            wrong += 1
            print("  BAD  table", name, "is not the one the claims were made with")
    for c in claims:
        if not c.get("compute"):
            print(f"  --   {c['id']:22s} {c['value']}   not recomputed here, see {c['evidence']}")
            continue
        v, e = value(c["compute"])
        tol = c.get("rounding", 0.006)
        ok = abs(v - c["value"]) <= tol and abs(e - c.get("error", 0)) <= max(tol, 0.12 * c.get("error", 0))
        wrong += not ok
        print(f"  {'ok' if ok else 'BAD':4s} {c['id']:22s} stated {c['value']:+.3f} +- {c.get('error', 0):.3f}   recomputed {v:+.3f} +- {e:.3f}   {c['text']}{'' if c['status'] == 'tested' else ' [' + c['status'] + ']'}")
    page = open(os.path.join(stored.HERE, "page", "index.html"), encoding="utf8").read()
    rows = json.loads(page.split("const ROWS = ")[1].split("; /* end */")[0])
    bad = 0
    product = list(csv.DictReader(open(os.path.join(stored.HERE, "products", "table_of_causes.csv"), encoding="utf8")))
    for r, p, (name, sample, kind, m) in zip(rows, product, causes.ROWS):
        v, e = causes.row(sample, kind, m)
        stored_row = [float(p[c]) for c in causes.COLUMNS] + [float(p[c + "_error"]) for c in causes.COLUMNS]
        same = lambda x: max(abs(a - b) for a, b in zip(x, [*v, *e])) < 0.0006
        in_use = causes.IN_USE.get(kind, {}).get(m)
        bad += (r["name"], r["momentum"]) != (name, m) or not same(r["value"] + r["error"]) or not same(stored_row) or r["in_use"] != in_use or p["in_use"] != str(in_use)
    bad += not len(rows) == len(product) == len(causes.ROWS)
    wrong += int(bad)
    print(f"  {'BAD' if bad else 'ok':4s} table of causes: {len(rows)} rows recomputed and compared with the page and with products/table_of_causes.csv, {bad} wrong")
    pairs = known_pairs()
    for name in TEXTS:
        n, unknown = check_text(os.path.join(stored.HERE, name), pairs)
        wrong += len(unknown)
        print(f"  {'BAD' if unknown else 'ok':4s} {name}: {n} numbers of the form a ± b, {len(unknown)} that are not a number of this project{': ' + '; '.join(unknown) if unknown else ''}")
    problems, entries, sentences, numbers = evidence.check()
    wrong += len(problems)
    print(f"  {'BAD' if problems else 'ok':4s} evidence for PROPOSAL.md: {entries} entries for {sentences} sentences and table cells, {numbers} numbers compared with the claims, {len(problems)} problems{': ' + '; '.join(problems) if problems else ''}")
    print(f"\n{len(claims)} claims, {sum(bool(c.get('compute')) for c in claims)} recomputed, {wrong} wrong")
    raise SystemExit(int(wrong > 0))


if __name__ == "__main__":
    main()
