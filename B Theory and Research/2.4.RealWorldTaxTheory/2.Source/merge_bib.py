"""Merge BibTeX files into one, keeping the first entry for each key and only the keys the master cites.

Usage (from the paper folder):
    python3 2.Source/merge_bib.py RealWorldTaxTheory.qmd out.bib in1.bib in2.bib ...

Entries are kept verbatim, including their `note` fields, which record what was checked and where.
"""
import re
import sys
from pathlib import Path


def entries(text):
    """Yield (key, entry text) for each @type{key, ...} entry, matching braces."""
    i = 0
    while True:
        m = re.compile(r"@(\w+)\s*\{\s*([^,\s]+)\s*,").search(text, i)
        if not m:
            return
        depth, j = 0, m.end() - 1
        start = text.index("{", m.start())
        j = start
        while j < len(text):
            if text[j] == "{":
                depth += 1
            elif text[j] == "}":
                depth -= 1
                if depth == 0:
                    break
            j += 1
        if m.group(1).lower() not in ("comment", "preamble", "string"):
            yield m.group(2), text[m.start(): j + 1]
        i = j + 1


def main(qmd, out, *bibs):
    cited = set(re.findall(r"@([A-Za-z][\w:-]*[\w])", Path(qmd).read_text(encoding="utf-8")))
    keep, seen = [], set()
    for b in bibs:
        for key, entry in entries(Path(b).read_text(encoding="utf-8")):
            if key in cited and key not in seen:
                seen.add(key)
                keep.append(entry)
    Path(out).write_text("\n\n".join(keep) + "\n", encoding="utf-8")
    missing = sorted(k for k in cited - seen if not k.startswith(("sec-", "tbl-", "fig-", "eq-")))
    print(f"wrote {out}: {len(keep)} entries")
    if missing:
        print("cited but not found:", ", ".join(missing))


if __name__ == "__main__":
    main(*sys.argv[1:])
