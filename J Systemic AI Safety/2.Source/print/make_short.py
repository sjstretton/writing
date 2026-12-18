"""Make the short edition of the report (about the length of version 1) from the full master.

    python make_short.py      # reads ../../SystemicAISafety-Full.qmd, writes ../../SystemicAISafety.qmd

The full edition stays as SystemicAISafety-Full.qmd. The short edition drops the reading guide,
the incident log, several detail tables and columns, Annex A (open questions) and most of
Shrinking the Target (which stays a stand-alone paper), and merges chapters 4–5, 8–10 and 14–15.
"""
import re
from pathlib import Path

PAPER = Path(__file__).resolve().parents[2]
FULL = PAPER / "SystemicAISafety-Full.qmd"
SHORT = PAPER / "SystemicAISafety.qmd"

text = FULL.read_text(encoding="utf-8")
_, yaml, body = text.split("---", 2)
L = body.split("\n")


def level(line):
    m = re.match(r"^(#{1,6}) ", line)
    return len(m.group(1)) if m else 0


def span(prefix):
    """(start, end) line range of the section whose heading starts with prefix."""
    hits = [i for i, l in enumerate(L) if level(l) and l.lstrip("#").strip().startswith(prefix)]
    if len(hits) > 1:
        hits = [i for i in hits if L[i].lstrip("#").strip() == prefix]
    assert len(hits) == 1, (prefix, hits)
    a = hits[0]
    lv = level(L[a])
    b = next((j for j in range(a + 1, len(L)) if level(L[j]) and level(L[j]) <= lv), len(L))
    return a, b


def drop(prefix):
    global L
    a, b = span(prefix)
    L = L[:a] + L[b:]


def demote(prefix, new_title=None):
    """Turn a top-level chapter into a level-2 section of the chapter before it."""
    global L
    a, b = span(prefix)
    for j in range(a, b):
        if level(L[j]):
            L[j] = "#" + L[j]
    if new_title:
        L[a] = "## " + new_title
    # its signpost goes: the chapter it joins has one
    seg = "\n".join(L[a:b])
    seg = re.sub(r'::: \{custom-style="Signpost"\}\n.*?\n:::\n', "", seg, count=1, flags=re.S)
    L = L[:a] + seg.split("\n") + L[b:]


def cut_between(start_text, end_text):
    """Remove the lines from the line starting with start_text up to (not including) the line starting with end_text."""
    global L
    a = next(i for i, l in enumerate(L) if l.startswith(start_text))
    b = next(i for i in range(a + 1, len(L)) if L[i].startswith(end_text))
    L = L[:a] + L[b:]


def table(header_prefix, cols, rows=None):
    """Keep only some columns (by index) and optionally the first `rows` data rows of a pipe table."""
    global L
    a = next(i for i, l in enumerate(L) if l.startswith("|") and l.startswith(header_prefix))
    b = a
    while b < len(L) and L[b].startswith("|"):
        b += 1
    out = []
    for k, line in enumerate(L[a:b]):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if rows is not None and k >= 2 + rows:
            break
        out.append("| " + " | ".join(cells[c] for c in cols) + " |")
    L = L[:a] + out + L[b:]


def drop_table(header_prefix, lead_prefix=None):
    """Remove a pipe table and, if given, the one-line lead-in just before it."""
    global L
    a = next(i for i, l in enumerate(L) if l.startswith("|") and l.startswith(header_prefix))
    b = a
    while b < len(L) and L[b].startswith("|"):
        b += 1
    if lead_prefix:
        k = max(i for i in range(a) if L[i].strip())
        assert L[k].startswith(lead_prefix), L[k][:60]
        a = k
    L = L[:a] + L[b:]


def drop_line(prefix):
    global L
    hits = [i for i, l in enumerate(L) if l.startswith(prefix)]
    assert len(hits) == 1, (prefix, hits)
    del L[hits[0]]


def part_page(prefix):
    """A Part heading keeps its one-paragraph intro but drops its chapter list; the first chapter follows on the same page."""
    global L
    a, b = span(prefix)
    seg = L[a:b]
    keep = []
    for line in seg:
        if re.match(r"^\d+\. \*\*", line):
            continue
        keep.append(line)
    L = L[:a] + keep + L[b:]
    nxt = b - (len(seg) - len(keep))
    L[nxt] = L[nxt] + " {.nobreak}"


# ---- front matter
cut_between("**What it means**", "# How to read this report")
drop("How to read this report")
part_page("Part I. The threat")
part_page("Part II. What can be done")

# ---- Part I
drop("Incident log, 2026")
drop("What this means for the rest of the report")
table("| Field | Feedback |", [0, 2, 3])
demote("5. Projections versus scenarios", "Projections versus scenarios: what the main authors say")
drop("Our scenario set to 2030")
table("| Author / work |", [0, 1, 3])
drop("What each actor wants")
table("| # | Threat | Mechanism |", [0, 1, 4, 5, 6])
demote("9. The next two years", "The next two years: p(doom) in 2027–28")
demote("10. What the simple model misses", "What the simple model misses, and what AI defense gives back")
drop("What this chapter changes")          # chapter 10's closing list; its points recur in Chapter 8
drop('Is "event horizon" the right word?')

# ---- Part II
drop("ControlAI in more detail")
drop("Prospects for alignment")
table("| Effort | Led by, date |", [0, 2, 3, 4])
demote("15. What the AI chiefs are asking for", "What the AI chiefs are asking for")
drop("Reading the convergence")
table("| Chief | Proposal |", [0, 1, 2])
table("| Bill or framework |", [0, 1, 3])
table("| Member | Role in 2027 |", [0, 2])
table("| Organization | Stance |", [0, 2])
table("| # | Provision | Why |", [0, 1, 4, 5])
drop("Contested design choices")
table("| Week | Action |", [0, 1])

# ---- second round of cuts, to reach about the length of version 1
cut_between("**Where we are**", "# Part I. The threat")
drop("Time to exploit today's models fully")
drop_table("| Field |")
drop_table("| Mechanism | What the simple model assumes |", "The multipliers are our judgments")
drop_table("| Defense | What it does |")
drop_line("![Missing mechanisms raise")
drop_line("![Cumulative probability of passing")
drop_table("| Actor | Floor now")
drop("Order of priority for 2027")
drop("Where they agree and where they split")
drop("How the proposals serve their authors")
drop("Who matters, and what they want")
drop("Sequencing and vehicles")
drop("Scenarios and their overrides")
drop("Event-horizon floors")
drop("Monte Carlo")
drop("The capability overhang")
drop("When do other fields catch up with mathematics?")
drop_line("![Near-term event probabilities")
drop_line("![Sensitivity of the 2027–28")
drop_table("| Horizon | P(passed by end-2027)", "The event horizons most likely")
drop_table("| Seed | Counters |", "Costs are the author's")
drop("A six-week plan for a Washington-based professional")
drop("How the estimates changed")

# ---- Annexes
drop("Annex A. Further issues and open questions")
a, b = span("Annex C. Shrinking the Target")
seg = L[a:b]
summ_a = next(i for i, l in enumerate(seg) if l.startswith("## Summary"))
summ_b = next(i for i in range(summ_a + 1, len(seg)) if level(seg[i]) == 2)
short_c = seg[:summ_a] + seg[summ_a + 1:summ_b] + [
    "The stand-alone paper, *Shrinking the Target*, sets out the threat surface, eight design principles, a sector-by-sector review, "
    "connectivity kill switches, shutdown layers at frontier AI facilities, offline and analogue reserves, and what Congress could do.", ""]
L = L[:a] + short_c + L[b:]

s = "\n".join(L)

# ---- renumber chapters
H = [l for l in s.split("\n") if re.match(r"^# \d+\. ", l)]
old_nums = [int(re.match(r"^# (\d+)\.", h).group(1)) for h in H]
newmap = {o: n for n, o in enumerate(old_nums, 1)}
merged = {5: 4, 9: 8, 10: 8, 15: 14}
for o, into in merged.items():
    newmap[o] = newmap[into]
for o, n in sorted(newmap.items()):
    s = re.sub(rf"^# {o}\. ", f"# @@{n}. ", s, flags=re.M)
s = s.replace("# @@", "# ")


def renum(m):
    nums = re.split(r"(, | and | to |–)", m.group(1))
    out = []
    for tok in nums:
        out.append(str(newmap.get(int(tok), tok)) if tok.isdigit() else tok)
    # collapse duplicates such as "8 and 8" or "8 to 8"
    joined = "".join(out)
    joined = re.sub(r"\b(\d+)(?:, | and | to |–)\1\b", r"\1", joined)
    plural = bool(re.search(r"(, | and | to |–)", joined))
    return ("Chapters " if plural else "Chapter ") + joined


s = re.sub(r"Chapters? (\d+(?:(?:, | and | to |–)\d+)*)", renum, s)

# ---- annex letters: B -> A, C -> B, D -> C, then the annexes intro
s = s.replace("Annex B", "@@A").replace("Annex C", "@@B").replace("Annex D", "@@C").replace("@@", "Annex ")
s = re.sub(r'(# Annexes\n\n::: \{custom-style="PartIntro"\}\n).*?(\n:::)',
           r"\1Annex A sets out the model behind the short-term numbers. Annex B summarizes *Shrinking the Target*, the stand-alone paper on how to reduce the attack surface. Annex C records how the report and its numbers have changed. Sources follow.\2", s, count=1, flags=re.S)
s = s.replace(", whether recursive self-improvement has begun, and the incident log for 2026.", " and whether recursive self-improvement has begun.")
s = s.replace("; a six-week plan for a Washington-based professional; and", ", and")
s = re.sub(r"^(# Annex [BC]\..*)$", r"\1 {.nobreak}", s, flags=re.M)
s = s.replace("# 11. The international landscape\n", "# 11. The international landscape and the AI chiefs\n")


# ---- executive summary to two pages
s = re.sub(r"^- \*\*Near-term events:\*\*.*\n", "", s, count=1, flags=re.M)
s = s.replace("The chapters that support these numbers are 3 and 8 to 11.", "Chapters 3, 7 and 8 support these numbers.")
laws = {
 "1. **Make it possible to say stop.**": "1. **Make it possible to say stop.** An AI Emergency Response Act: incident reporting in 24–72 hours, shutdown capability, and tested non-AI fallbacks. January–March 2027.",
 "2. **Put independent eyes inside the frontier.**": "2. **Put independent eyes inside the frontier.** A Frontier Oversight Act: embedded evaluators, notice before internal deployment, a 60–90-day RSI wait. By mid-2027.",
 "3. **Secure the crown jewels and the bio front.**": "3. **Secure the crown jewels and the bio front.** In the FY2028 defense bill: security level 4 for frontier weights, chip tracking, DNA-synthesis screening.",
 "4. **Fund the seeds that must grow.**": "4. **Fund the seeds that must grow.** About $1–3 billion a year at full size for bio defense, containment, verification and a US–China technical channel.",
}
for k, v in laws.items():
    s = re.sub(r"^" + re.escape(k) + r".*$", v.replace("\\", "\\\\"), s, count=1, flags=re.M)
dec_a = s.index("**Executive decisions for the next few weeks**")
dec_b = s.index("# Part I. The threat")
s = s[:dec_a] + """**Executive decisions for the next few weeks:** treat frontier weights and research agents as national security assets; watch for RSI at US and Chinese labs; use the January 2027 Anthropic restart to put conditional pacing into law; speed the post-quantum migration; and turn the US–China incident channel into technical confidence-building measures, starting with human control of nuclear launch.

""" + s[dec_b:]

# ---- version history: add this edition
s = re.sub(r"^(\| 2\.3 \| 9 December 2026 \|.*)$",
           r"\1\n| 3.0 | 17 December 2026 | Short edition, about the length of version 1: reading guide, incident log, open questions and most of *Shrinking the Target* removed; Chapters 4–5, 8–10 and 14–15 merged; detail tables cut back. The full edition is kept |", s, count=1, flags=re.M)

yaml = yaml.replace('version: "2.3"', 'version: "3.0"').replace('date: "9 December 2026"', 'date: "17 December 2026"')
SHORT.write_text("---" + yaml + "---" + s, encoding="utf-8")
print("chapters:", newmap)
print("words:", len(s.split()))
