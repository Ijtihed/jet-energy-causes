"""Every sentence of PROPOSAL.md and what stands behind it (evidence.json).

python -m jetscope.evidence          checks the list
python -m jetscope.evidence write    writes EVIDENCE.md from evidence.json

Checked: each quote stands word for word in PROPOSAL.md; together the quotes cover every sentence and every number of it; each number with a claim has the value,
the error and the sign of that claim; the files named exist; EVIDENCE.md is up to date. NOT checked: whether a paper says what I say it says. For that the entry names the place.
"""
import json
import os
import re
import sys

from .stored import HERE

KINDS = {"recomputed": "A number that `python -m jetscope check` calculates again from the stored tables", "stored result": "The result of a test, with its rule and its output in the case folder. Not recalculated by the check",
         "public source": "A paper, a public file or public code. The address and the place are given", "proof": "Proved in Lean 4", "record": "Seen in the files and commit times of the working project only. A reader from outside cannot prove it",
         "plan": "What I intend to do. Nothing to prove yet", "judgement": "My own reading or reasoning", "about me": "To be checked with the application"}


TITLES = ["In short.", "What this shows.", "A small blind test.", "How I check."]      # words in bold that only name a paragraph


def plain(text):
    return re.sub(r"\s+", " ", re.sub(r"\*\*|(?<!\w)\*|\*(?!\w)|`|^#+ |^- |^!\[.*$", "", text, flags=re.M)).strip()


def pieces(path):
    """The proposal as a list of sentences and table cells, without the headings"""
    out, lines = [], [x.strip() for x in open(path, encoding="utf8")] + [""]
    for line, after in zip(lines, lines[1:]):
        if not line or line.startswith(("#", "![", "|---")) or after.startswith("|---"):
            continue
        if line.startswith("|"):
            out += [plain(c) for c in line.strip("|").split("|")]
        else:
            out += re.split(r"(?<=[.?!:])\s+(?=[A-Z\"0-9])", plain(line))
    return [x for x in out if x]


def shown(text):
    """'+2.80 ± 0.38%' -> sign, value, error, decimals"""
    m = re.fullmatch(r"([+\-\u2212]?)(\d+(?:\.(\d+))?)(?: ± (\d+(?:\.(\d+))?))?%?", text.strip())
    return {"+": 1, "-": -1, "\u2212": -1, "": 0}[m[1]], float(m[2]), float(m[4]) if m[4] else None, len(m[3] or ""), len(m[5] or "")


def agrees(text, claim, scale=1, shift=0):
    """Is the number in the text the rounded claim, times scale plus shift, with the right sign if it has one?"""
    sign, value, error, d, de = shown(text)
    v = claim["value"] * scale + shift
    ok = abs(value - abs(v)) <= .5001 * 10 ** -d + 1e-9 and (not sign or sign * v > 0)
    return ok and (error is None or abs(error - claim.get("error", 0) * scale) <= .5001 * 10 ** -de + 1e-9)


def load():
    return json.load(open(os.path.join(HERE, "evidence.json"), encoding="utf8"))["evidence"]


def check():
    """List of problems"""
    claims = {c["id"]: c for c in json.load(open(os.path.join(HERE, "claims.json"), encoding="utf8"))["claims"]}
    path, bad, items = os.path.join(HERE, "PROPOSAL.md"), [], load()
    whole = plain(open(path, encoding="utf8").read())
    left = pieces(path)
    numbers = 0
    for e in items:
        name = f"{e['id']} \"{e['quote'][:50]}\""
        if plain(e["quote"]) not in whole:
            bad.append(name + ": not in PROPOSAL.md")
        if e["kind"] not in KINDS:
            bad.append(name + ": unknown kind " + e["kind"])
        for text, claim in e.get("numbers", {}).items():
            numbers += 1
            claim, _, scale = claim.partition(" x ")      # 'CLAIM', 'CLAIM x 100' or 'CLAIM x 100 - 100'
            scale, _, off = scale.partition(" - ")
            if text not in e["quote"]:
                bad.append(f"{name}: {text} is not in the quote")
            elif claim not in claims:
                bad.append(f"{name}: no claim {claim}")
            elif claims[claim]["status"] in ("withdrawn", "replaced"):
                bad.append(f"{name}: {claim} is {claims[claim]['status']}")
            elif not agrees(text, claims[claim], float(scale or 1), -float(off or 0)):
                bad.append(f"{name}: {text}, but {claim} is {claims[claim]['value']} ± {claims[claim].get('error', 0)}")
            elif e["kind"] == "recomputed" and not claims[claim].get("compute"):
                bad.append(f"{name}: {claim} is not recomputed")
        for s in e.get("see", []):
            if not s.startswith("http") and not os.path.exists(os.path.join(HERE, s.split("#")[0])):
                bad.append(f"{name}: no file {s}")
    quotes = [plain(e["quote"]) for e in items] + TITLES
    missing = [p for p in left if not any(p in q or q in p for q in quotes)]
    bad += [f'no evidence for: "{p}"' for p in missing]
    for p in left:      # every number of a covered sentence stands in a quote
        rest = p
        for q in quotes:
            rest = "" if rest in q else rest.replace(q, "")
        if re.search(r"\d", rest):
            bad.append(f'number without evidence in: "{rest.strip()[:90]}"')
    target = os.path.join(HERE, "EVIDENCE.md")
    if not os.path.exists(target) or open(target, encoding="utf8").read() != text_of(items, claims):
        bad.append("EVIDENCE.md is not up to date: python -m jetscope.evidence write")
    return bad, len(items), len(left), numbers


def link(s):
    if s.startswith("http"):
        return f"[{re.sub(r'^https?://(www[.])?', '', s).replace('arxiv.org/abs/', 'arXiv:')[:60]}]({s})"
    return f"[{s}]({s})"


def text_of(items, claims):
    n = {k: sum(e["kind"] == k for e in items) for k in KINDS}
    out = ["# What stands behind each sentence of the proposal", "",
           "Written by `python -m jetscope.evidence write` from `evidence.json`. `python -m jetscope check` tests that every sentence and number of [PROPOSAL.md](PROPOSAL.md) is in this list, "
           "that the quotes are exact, and that the numbers are those of `claims.json`, with their signs. Whether a paper says what I say it says you have to read yourself; the place is given.", "",
           "| Kind of evidence | Entries | Meaning |", "|---|---|---|"]
    out += [f"| {k} | {n[k]} | {v} |" for k, v in KINDS.items() if n[k]]
    section = None
    for e in items:
        if e["section"] != section:
            section = e["section"]
            out += ["", "## " + section, "| | Sentence | Kind | What stands behind it |", "|---|---|---|---|"]
        parts = [e["why"]] if e.get("why") else []
        for t, c in e.get("numbers", {}).items():
            c = c.partition(" x ")[0]
            x = claims[c]
            parts.append(f"{t} = `{c}`" + (f" (`{x['compute']}`)" if x.get("compute") else f" ([result]({x['evidence']}))"))
        parts += [link(s) for s in e.get("see", [])]
        out.append(f"| {e['id']} | {plain(e['quote']).replace('|', '/')} | {e['kind']} | {'. '.join(p.rstrip('.') for p in parts)} |")
    return "\n".join(out) + "\n"


def main():
    if sys.argv[1:] == ["write"]:
        claims = {c["id"]: c for c in json.load(open(os.path.join(HERE, "claims.json"), encoding="utf8"))["claims"]}
        open(os.path.join(HERE, "EVIDENCE.md"), "w", encoding="utf8", newline="\n").write(text_of(load(), claims))
    bad, entries, sentences, numbers = check()
    print("\n".join("  BAD  " + b for b in bad) + ("\n" if bad else "") + f"{entries} entries for {sentences} sentences and table cells of PROPOSAL.md, {numbers} numbers compared with claims.json, {len(bad)} problems")
    raise SystemExit(int(bool(bad)))


if __name__ == "__main__":
    main()
