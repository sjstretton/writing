"""Join the three notes of Real World Tax Theory (2.4, 2.5, 2.6) into one paper.

Usage (from the paper folder, B Theory and Research/2.4.RealWorldTaxTheory):
    python3 2.Source/build_parts1to3.py

Writes RealWorldTaxTheoryParts1to3.qmd and RealWorldTaxTheoryParts1to3.bib. The three part masters and
2.Source/parts1to3-front.md are the files to edit; the joined .qmd is generated and is overwritten each time.

What the script changes in each part, and nothing else:
  - drops the YAML header, the disclaimer line and the References heading (one reference list at the end);
  - moves every heading down one level under a part heading, and renames the part's executive summary;
  - prefixes cross-reference labels (sec-, tbl-, fig-, eq-) with the part number, so labels cannot collide;
  - points figure paths at the part's own folder;
  - replaces citations of the other parts (as separate manuscripts) with "Part N" or removes them where the
    sentence already names the part, and writes "this part" for "this note";
  - moves annexes to the end of the paper.
"""
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]          # 2.4.RealWorldTaxTheory
ROOT = HERE.parent                                   # B Theory and Research
OUT = "RealWorldTaxTheoryParts1to3"

PARTS = [
    (1, HERE / "RealWorldTaxTheory.qmd", "", "What to tax (theory, history and instruments)"),
    (2, ROOT / "2.5.BasisOfTax" / "BasisOfTax.qmd", "../2.5.BasisOfTax/", "Who can collect it (avoidance and the basis of tax)"),
    (3, ROOT / "2.6.TaxTransitions" / "TaxTransitions.qmd", "../2.6.TaxTransitions/", "How to get there (the politics of transition)"),
]
PAGEBREAK = '```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```'   # each part starts a new page in Word
SELF = {"StrettonRN24": 1, "StrettonRN25": 2, "StrettonRN26": 3}   # the parts cited as separate manuscripts


def strip_front(text):
    """Drop the YAML header and the italic disclaimer line that follows it."""
    m = re.match(r"---\n.*?\n---\n", text, re.S)
    body = text[m.end():]
    body = re.sub(r"\A\s*\*Theory and Research Note No\.[^\n]*\*\n", "", body)
    return body.lstrip("\n")


def self_cites(text, n):
    """[@StrettonRN24] and the like: remove where the sentence already names the part, else write (Part N)."""
    def repl(m):
        k = SELF[m.group(2)]
        before = text[max(0, m.start() - 400):m.start()]
        sentence = re.split(r"(?<=[.!?])\s|\n", before)[-1]
        if f"Part {k}" in sentence:
            return ""
        return f" (Part {k})"
    text = re.sub(r"( ?)\[@(StrettonRN2[456])\]", repl, text)
    left = re.findall(r"@StrettonRN2[456]", text)
    if left:
        sys.exit(f"Part {n}: a citation of another part is in a form this script does not handle: {left}")
    return text


def transform(n, path, prefix, title):
    text = strip_front(path.read_text(encoding="utf-8"))
    # labels and references
    text = re.sub(r"(?<=[#@])(sec|tbl|fig|eq)-", lambda m: f"{m.group(1)}-p{n}-", text)
    # figure paths
    if prefix:
        text = text.replace("](2.Source/figures/", f"]({prefix}2.Source/figures/")
        text = text.replace("`2.Source/", f"`{prefix}2.Source/")   # script paths named in captions
    text = self_cites(text, n)
    # wording that assumes a separate note
    for a, b in [("beside this note", "kept with this part"), ("Part 1 of this series", "Part 1"),
                 ("This note", "This part"), ("this note", "this part"), ("The note", "This part")]:
        text = text.replace(a, b)

    body, annexes, out, target, fence = [], [], None, None, False
    target = body
    for line in text.split("\n"):
        if line.startswith("```"):
            fence = not fence
        if not fence and line.startswith("# "):
            if re.match(r"# References\b", line):
                target = None                      # drop the heading and the refs div that follows
                continue
            if "{.appendix}" in line:
                target = annexes
                target.append(line)
                continue
            if re.match(r"# Executive summary\b", line):
                target = body
                target.append(f"## Summary of Part {n} {{.unnumbered}}")
                continue
            target = body
        if target is None:
            continue
        if not fence and re.match(r"#{1,5} ", line):
            line = "#" + line if target is body else line
        target.append(line)
    part = [PAGEBREAK, "", f"# {title} {{#sec-part{n}}}", ""] + body
    return "\n".join(part).rstrip() + "\n", "\n".join(annexes).rstrip() + "\n" if annexes else ""


def main():
    front = (HERE / "2.Source" / "parts1to3-front.md").read_text(encoding="utf-8")
    pieces, annexes = [front.rstrip() + "\n"], []
    for n, path, prefix, title in PARTS:
        body, ann = transform(n, path, prefix, title)
        pieces.append(body)
        if ann:
            annexes.append(ann)
    pieces.append("# References {.unnumbered}\n\n::: {#refs}\n:::\n")
    pieces.extend(annexes)
    (HERE / f"{OUT}.qmd").write_text("\n".join(pieces), encoding="utf-8")

    bibs = [str(HERE / "RealWorldTaxTheory.bib"), str(ROOT / "2.5.BasisOfTax" / "BasisOfTax.bib"),
            str(ROOT / "2.6.TaxTransitions" / "TaxTransitions.bib")]
    subprocess.run([sys.executable, str(HERE / "2.Source" / "merge_bib.py"), f"{OUT}.qmd", f"{OUT}.bib"] + bibs,
                   cwd=HERE, check=True)
    bib = HERE / f"{OUT}.bib"
    # one spelling of an author's name, or the citations print with initials
    bib.write_text(bib.read_text(encoding="utf-8").replace("Kleven, Henrik Jacobsen", "Kleven, Henrik"), encoding="utf-8")
    words = len((HERE / f"{OUT}.qmd").read_text(encoding="utf-8").split())
    print(f"wrote {OUT}.qmd ({words} words) and {OUT}.bib")


if __name__ == "__main__":
    main()
