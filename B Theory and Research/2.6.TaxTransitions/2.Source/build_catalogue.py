"""Build the case catalogue for note 2.6 from the coded case files.

Reads every `2.Source/cases/*.jsonl` (one JSON object per line, one line per case; fields in
`5.Notes/CodingBrief.md`), applies the editorial changes in `2.Source/overrides.json` (duplicates
dropped, fields corrected), cleans the codes, and writes:

    2.Source/CaseCatalogue.csv     every case and every coded field (the dataset)
    CaseCatalogue.xlsx             the same, as a filterable spreadsheet for reading
    CaseCatalogue.qmd              the catalogue as a document: every case, what happened and why (generated: do not edit)
    2.Source/figures/fig1-outcomes.png    outcomes by family
    2.Source/catalogue_stats.md    the numbers quoted in the text of the note
    the generated blocks of TaxTransitions.qmd, between the markers
        <!-- BEGIN GENERATED: name -->  ...  <!-- END GENERATED: name -->
    (the counts, the summary tables, and the index of cases in Annex A)

Run from the paper folder:
    python3 2.Source/build_catalogue.py            build everything
    python3 2.Source/build_catalogue.py --check    report problems in the case files only
"""
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
QMD = PAPER / "TaxTransitions.qmd"

FAMILIES = {
    "P": "Progressive taxes",
    "L": "Land and rent",
    "E": "Fuel and externalities",
    "B": "Integrated benefits",
    "C": "Comparison group: broad-based taxes",
}
OUTCOMES = {
    "D": "Durable",
    "E": "Eroded",
    "R": "Reversed",
    "N": "Never implemented",
    "W": "Withdrawn or defeated",
    "X": "Not attempted",
    "T": "Too early to tell",
}
FIELDS = ["id", "family", "sub", "country", "name", "instrument", "proposed", "in_force", "ended", "outcome",
          "what", "why", "losers", "salience", "package", "protection", "mandate", "timing", "admin",
          "revenue_use", "hyp", "sources", "status", "pair", "tier"]
HYPS = {
    "H1": "Concentrated, organized losers",
    "H2": "Visible mass losers",
    "H3": "Salience",
    "H4": "Swap beats add",
    "H5": "Gradualism and protection",
    "H6": "Valuation shock",
    "H7": "Escalators break at price peaks",
    "H8": "Windows",
    "H9": "Mandate and trust",
    "H10": "Experience effect",
    "H11": "Reversal cycle",
    "H12": "Administrative readiness",
    "H13": "Naming",
    "H14": "Fairness sequencing",
    "H15": "Revenue use",
    "H16": "Erosion by neglect",
}
UK = {"united kingdom", "uk", "great britain", "england", "scotland", "wales", "northern ireland",
      "england and wales", "britain"}


REGIONS = {
    "Europe": {"france", "germany", "italy", "ireland", "sweden", "denmark", "switzerland", "norway", "netherlands", "spain",
               "greece", "russia", "european union", "poland", "hungary", "finland", "austria", "estonia", "lithuania",
               "portugal", "slovenia", "croatia", "czech republic", "czechoslovakia", "euro area", "cyprus", "iceland",
               "belgium", "slovakia", "luxembourg", "latvia", "oecd"},
    "North America": {"united states", "canada"},
    "Australia and New Zealand": {"australia", "new zealand"},
    "Asia": {"japan", "india", "south korea", "korea", "singapore", "indonesia", "malaysia", "china", "hong kong", "taiwan",
             "mongolia", "kazakhstan"},
    "Latin America and the Caribbean": {"brazil", "chile", "mexico", "bolivia", "ecuador", "colombia", "argentina",
                                        "nicaragua", "haiti", "venezuela", "jamaica", "peru", "uruguay"},
    "Africa and the Middle East": {"south africa", "ghana", "nigeria", "iran", "egypt", "jordan", "yemen", "sudan", "morocco",
                                   "sierra leone", "namibia", "israel", "zambia", "tanzania", "zimbabwe", "kenya",
                                   "gulf states"},
}
REGION_ORDER = ["United Kingdom", "Europe", "North America", "Australia and New Zealand", "Asia",
                "Latin America and the Caribbean", "Africa and the Middle East", "Several regions"]


def region(c):
    if c["uk"]:
        return "United Kingdom"
    parts = [x.strip().lower() for x in re.split(r",| and |\(", c["country"]) if x.strip()]
    found = {r for r, names in REGIONS.items() for x in parts if any(x.startswith(n) for n in names)}
    if len(found) == 1:
        return found.pop()
    return "Several regions"


def year(v):
    if v in (None, "", "null", "n/a"):
        return None
    m = re.search(r"\d{4}", str(v))
    return int(m.group()) if m else None


def first(v, allowed, default=""):
    """Agents sometimes write 'partial (phase-in)' or 'D/E': keep the first allowed code found."""
    s = str(v or "").strip().lower()
    for a in sorted(allowed, key=len, reverse=True):
        if s.startswith(a.lower()):
            return a
    for a in sorted(allowed, key=len, reverse=True):
        if a.lower() in s:
            return a
    return default


def clean(rec, problems, src):
    c = {k: rec.get(k) for k in FIELDS}
    cid = str(c["id"] or "?")
    c["family"] = str(c["family"] or "").strip().upper()[:1]
    if c["family"] not in FAMILIES:
        problems.append(f"{src} {cid}: family {rec.get('family')!r}")
    oc = str(c["outcome"] or "").strip().upper()[:1]
    if oc not in OUTCOMES:
        problems.append(f"{src} {cid}: outcome {rec.get('outcome')!r}")
    c["outcome"] = oc
    for k in ("proposed", "in_force", "ended"):
        c[k] = year(c[k])
    c["losers"] = first(c["losers"], ["organized", "group", "mass-visible", "mass-hidden", "top"])
    c["salience"] = first(c["salience"], ["high", "medium", "low"])
    c["package"] = first(c["package"], ["add", "swap", "cut", "restructure"])
    c["protection"] = first(c["protection"], ["none", "partial", "full"])
    c["mandate"] = first(c["mandate"], ["manifesto", "crisis", "external", "referendum", "cross-party",
                                        "surprise", "court", "none"])
    c["timing"] = first(c["timing"], ["war", "crisis", "honeymoon", "mid-term", "late-term"])
    c["admin"] = first(c["admin"], ["not-ready", "partial", "ready"])
    c["revenue_use"] = first(c["revenue_use"], ["general", "earmarked", "returned", "n/a"])
    c["status"] = first(c["status"], ["verified", "partly", "memory"], "memory")
    hyp = c["hyp"] or []
    if isinstance(hyp, str):
        hyp = re.findall(r"H\d+[+-]?", hyp)
    c["hyp"] = [h for h in (str(x).strip().replace("−", "-") for x in hyp) if re.fullmatch(r"H\d+[+-]?", h)]
    src_list = c["sources"] or []
    if isinstance(src_list, str):
        src_list = [src_list]
    c["sources"] = [str(s).strip() for s in src_list if str(s).strip()]
    t = re.search(r"[123]", str(c["tier"] or ""))
    c["tier"] = int(t.group()) if t else 1
    for k in ("sub", "country", "name", "instrument", "what", "why", "pair"):
        c[k] = re.sub(r"\s+", " ", str(c[k] or "")).replace("—", ", ").replace(" – ", ", ").strip()
    c["uk"] = c["country"].lower() in UK or cid.startswith("UK-")
    for k in ("name", "country", "what", "why"):
        if not c[k]:
            problems.append(f"{src} {cid}: empty {k}")
    return c


def load():
    cases, problems, seen = [], [], set()
    ov = json.loads((HERE / "overrides.json").read_text(encoding="utf-8")) if (HERE / "overrides.json").exists() else {}
    drop, fix = ov.get("drop", {}), ov.get("set", {})
    for f in sorted((HERE / "cases").glob("*.jsonl")):
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError as e:
                problems.append(f"{f.name} line {n}: not JSON ({e})")
                continue
            if str(rec.get("id")) in drop:
                continue
            rec.update(fix.get(str(rec.get("id")), {}))
            c = clean(rec, problems, f.name)
            if c["id"] in seen:
                problems.append(f"{f.name}: duplicate id {c['id']}")
            seen.add(c["id"])
            cases.append(c)
    return cases, problems


# ---------- outputs

def write_csv(cases):
    out = HERE / "CaseCatalogue.csv"
    with out.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(FIELDS)
        for c in cases:
            w.writerow(["; ".join(c[k]) if isinstance(c[k], list) else ("" if c[k] is None else c[k]) for k in FIELDS])
    return out


def write_xlsx(cases):
    try:
        from openpyxl import Workbook
        from openpyxl.styles import Alignment, Font, PatternFill
        from openpyxl.utils import get_column_letter
    except ImportError:
        print("openpyxl not installed: no xlsx written")
        return None
    wb = Workbook()
    ws = wb.active
    ws.title = "Cases"
    cols = [("id", 10), ("family", 7), ("sub", 16), ("country", 16), ("name", 34), ("proposed", 9), ("in_force", 9),
            ("ended", 8), ("outcome", 8), ("what", 60), ("why", 60), ("losers", 13), ("salience", 9), ("package", 11),
            ("protection", 10), ("mandate", 11), ("timing", 10), ("admin", 10), ("revenue_use", 11), ("hyp", 22),
            ("pair", 26), ("tier", 5), ("status", 9), ("instrument", 50), ("sources", 80)]
    ws.append([k for k, _ in cols])
    for c in cases:
        ws.append(["; ".join(c[k]) if isinstance(c[k], list) else c[k] for k, _ in cols])
    head = PatternFill("solid", fgColor="1E3A2B")
    for i, (k, wdt) in enumerate(cols, 1):
        cell = ws.cell(row=1, column=i)
        cell.font = Font(bold=True, color="FFFFFF", name="Calibri")
        cell.fill = head
        ws.column_dimensions[get_column_letter(i)].width = wdt
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "F2"
    ws.auto_filter.ref = ws.dimensions
    key = wb.create_sheet("Codes")
    key.append(["Field", "Code", "Meaning"])
    for k, v in FAMILIES.items():
        key.append(["family", k, v])
    for k, v in OUTCOMES.items():
        key.append(["outcome", k, v])
    for k, v in HYPS.items():
        key.append(["hyp", k, v + " (+ supports, - contradicts)"])
    key.append(["status", "verified / partly / memory", "dates and outcome checked against a source / some checked / not checked"])
    key.append(["tier", "1 / 2 / 3", "catalogue row / structured brief / deep UK case study"])
    for i, wdt in enumerate((12, 28, 90), 1):
        key.column_dimensions[get_column_letter(i)].width = wdt
    for cell in key[1]:
        cell.font = Font(bold=True)
    out = PAPER / "CaseCatalogue.xlsx"
    wb.save(out)
    return out


def pct(n, d):
    return f"{round(100 * n / d)}%" if d else "n/a"


def tbl_outcome_by_family(cases):
    rows = ["| Family | Cases | D | E | R | N | W | X | T |",
            "|------------------------|-----:|----:|----:|----:|----:|----:|----:|----:|"]
    short = dict(FAMILIES, C="Comparison group")
    tot = Counter()
    for f, label in short.items():
        sub = [c for c in cases if c["family"] == f]
        if not sub:
            continue
        n = Counter(c["outcome"] for c in sub)
        tot.update(n)
        rows.append(f"| {label} | {len(sub)} | " + " | ".join(str(n.get(o, 0)) for o in OUTCOMES) + " |")
    rows.append(f"| **All** | **{len(cases)}** | " + " | ".join(f"**{tot.get(o, 0)}**" for o in OUTCOMES) + " |")
    uk = [c for c in cases if c["uk"]]
    n = Counter(c["outcome"] for c in uk)
    rows.append(f"| *of which United Kingdom* | {len(uk)} | " + " | ".join(str(n.get(o, 0)) for o in OUTCOMES) + " |")
    return "\n".join(rows)


FEATURES = [
    ("package", "How it was packaged", [("swap", "Swap: another tax cut, or revenue returned"), ("add", "Add: a pure new burden"),
                                        ("restructure", "Restructure"), ("cut", "Cut")]),
    ("protection", "Protection for losers", [("full", "Full"), ("partial", "Partial"), ("none", "None")]),
    ("salience", "Salience of the payment", [("low", "Low: withheld or embedded"), ("medium", "Medium"), ("high", "High: bill or pump price")]),
    ("losers", "Who lost", [("top", "The rich few"), ("organized", "An organized sector"), ("group", "An identifiable group of households"),
                            ("mass-hidden", "Many households, loss hidden"), ("mass-visible", "Many households, loss visible")]),
    ("mandate", "Mandate", [("cross-party", "Cross-party"), ("manifesto", "Manifesto"), ("referendum", "Referendum"), ("crisis", "Crisis"),
                            ("external", "External (IMF, EU, creditors)"), ("surprise", "Surprise"), ("none", "None")]),
    ("admin", "Administration", [("ready", "Ready"), ("partial", "Partly ready"), ("not-ready", "Not ready")]),
]


def tbl_features(cases):
    """Among cases a government tried and whose fate is known (D, E, R, N, W)."""
    tried = [c for c in cases if c["outcome"] in "DERNW"]
    rows = ["| Design feature | Cases | Durable | Eroded | Failed |",
            "|--------------------------------------------|------:|--------:|--------:|--------:|"]
    for key, label, values in FEATURES:
        rows.append(f"| **{label}** | | | | |")
        for v, vlabel in values:
            sub = [c for c in tried if c[key] == v]
            if len(sub) < 3:
                continue
            n = Counter(c["outcome"] for c in sub)
            fail = n["R"] + n["N"] + n["W"]
            rows.append(f"| {vlabel} | {len(sub)} | {pct(n['D'], len(sub))} | {pct(n['E'], len(sub))} | {pct(fail, len(sub))} |")
    return "\n".join(rows), len(tried)


def tbl_hyp(cases):
    plus, minus = Counter(), Counter()
    for c in cases:
        for h in c["hyp"]:
            code = re.match(r"H\d+", h).group()
            (minus if h.endswith("-") else plus)[code] += 1
    rows = ["| Hypothesis | Cases that support it | Cases that contradict it |",
            "|----------------------------------------|-------------:|-------------:|"]
    for h, label in HYPS.items():
        rows.append(f"| {h} {label} | {plus[h]} | {minus[h]} |")
    return "\n".join(rows)


def years(c):
    a, b, e = c["proposed"], c["in_force"], c["ended"]
    if b and e:
        return f"{b}" if b == e else f"{b}–{e}"
    if b:
        return f"{b}–"
    if a and e and e != a:
        return f"({a}–{e})"
    return f"({a})" if a else ""


_GENERIC = re.compile(r"^\(?(from memory|checked from memory only|partly from memory|not checked|treat as unverified|figures from memory)"
                      r"(; (not checked|not rechecked|figures not checked))?\.?\)?$", re.I)


def tidy(s):
    """For the printed catalogue only: drop bare status notes ("From memory."), which the dagger marks already carry."""
    s = s.replace(" this session", "")
    parts = re.split(r"(?<=[.!?)])\s+(?=[A-Z(])", s)
    return " ".join(x for x in parts if not _GENERIC.match(x.strip()))


def esc(s):
    return s.replace("|", "/").replace("$", "\\$").replace("*", "\\*").replace("@", "\\@").replace("~", "\\~").replace("^", "\\^")


def ordered(sub):
    return sorted(sub, key=lambda c: (not c["uk"], c["country"], c["proposed"] or c["in_force"] or 0))


def where(c):
    return "UK" if c["uk"] and c["country"].lower() in UK else c["country"]


def mark(c):
    return "" if c["status"] == "verified" else (" †" if c["status"] == "partly" else " ‡")


def short_name(c):
    """Drop a trailing bracket of dates from the name: the years have their own column."""
    return re.sub(r"\s*\((?:[^()]*\d{4}[^()]*)\)\s*$", "", c["name"]).strip() or c["name"]


def index(cases):
    """Annex A of the note: where the cases come from (family by region)."""
    short = {"P": "Progressive", "L": "Land, rent", "E": "Fuel, harms", "B": "Benefits", "C": "Comparison"}
    fams = [f for f in short if any(c["family"] == f for c in cases)]
    rows = ["| Region | " + " | ".join(short[f] for f in fams) + " | All |",
            "|-----------------------|" + "|".join("---------------:" for _ in fams) + "|--------:|"]
    for r in REGION_ORDER:
        sub = [c for c in cases if region(c) == r]
        if not sub:
            continue
        n = Counter(c["family"] for c in sub)
        rows.append(f"| {r} | " + " | ".join(str(n.get(f, 0)) for f in fams) + f" | {len(sub)} |")
    n = Counter(c["family"] for c in cases)
    rows.append("| **All** | " + " | ".join(f"**{n.get(f, 0)}**" for f in fams) + f" | **{len(cases)}** |")
    return "\n".join(rows) + "\n\n: Cases in the first catalogue, by region and family {#tbl-regions}"


CAT_HEAD = """---
# GENERATED by 2.Source/build_catalogue.py from 2.Source/cases/*.jsonl. Do not edit: edit the case files and rebuild.
title: "The Case Catalogue"
subtitle: "Annex to Why Good Taxes Fail, and How Some Succeed: {n} Attempts to Reform Taxes and Benefits, What Happened and Why"
short-title: "The Case Catalogue"
series: "Theory and Research Note No. 2.6, Annex"
version: "0.1"
author:
  - name: "Stephen J. Stretton"
    note: "Writing in a personal capacity."
date: "December 2026"
abstract: |
  This annex lists the {n} cases behind Theory and Research Note No. 2.6. Each is one attempt to introduce, raise, reform or remove a tax or a benefit, or one recommendation of an official review that no government took up. The cases fall into four families (progressive taxes, land and rent, fuel and externalities, integrated benefits) and a comparison group of broad-based taxes. Each entry gives the years, the outcome, what happened and the main reason the sources give. The catalogue is a first pass, compiled from secondary sources with AI research assistance and coded once: a dagger marks a case that is only partly checked, and a double dagger one still to be checked. The spreadsheet `CaseCatalogue.xlsx` holds every coded field and the sources for each case.
keywords: [tax reform, case studies, political economy of reform]
number-sections: false
format:
  docx: default
---

*Annex to Theory and Research Note No. 2.6, December 2026. Stephen J. Stretton, writing in a personal capacity. The views expressed are the author's own and do not represent those of any institution with which he is or has been affiliated.*

# How to read the catalogue

**Each entry is one case.** It opens with the name and the country, then the years in force (or, in brackets, the years of a proposal that never took effect) and the outcome: durable, eroded, reversed, never implemented, withdrawn or defeated, not attempted, or too early to tell. Then it says what happened and why, as the sources explain it. Within each family the United Kingdom comes first, then other countries in alphabetical order, each in order of date. A few entries summarize several similar cases in one row.

**The catalogue is a first pass.** A dagger (†) marks a case whose dates and outcome were only partly checked against a source. A double dagger (‡) marks one that rests on the coder's knowledge and is still to be checked. Cases without a mark were checked against at least one source, listed in the spreadsheet.

"""


def catalogue_doc(cases):
    out = [CAT_HEAD.format(n=len(cases))]
    for f, label in FAMILIES.items():
        sub = ordered([c for c in cases if c["family"] == f])
        if not sub:
            continue
        out.append(f"# {label} ({len(sub)} cases)\n")
        for head, part in (("United Kingdom", [c for c in sub if c["uk"]]), ("Other countries", [c for c in sub if not c["uk"]])):
            if not part:
                continue
            out.append(f"## {head} ({len(part)})\n")
            for c in part:
                yrs = years(c)
                out.append(f"**{esc(c['name'])}** ({esc(where(c))}){mark(c)}. *{yrs + '. ' if yrs else ''}"
                           f"{OUTCOMES.get(c['outcome'], '?')}.* {esc(tidy(c['what']))} *Why:* {esc(tidy(c['why']))}\n")
    path = PAPER / "CaseCatalogue.qmd"
    path.write_text("\n".join(out), encoding="utf-8")
    return path


def figure(cases):
    """Figure 1: outcomes by family, as stacked horizontal bars (counts)."""
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not installed: no figure")
        return None
    # ordered scale: survived (blue), failed (red), not attempted (gray). Checked with the dataviz validator
    # for separation under color-blindness; counts are printed on the segments and in Table 2.
    order = [("D", "Durable", "#1F4E79"), ("E", "Eroded", "#8FB3D9"), ("R", "Reversed", "#9E3520"),
             ("N", "Never implemented", "#D96B45"), ("W", "Withdrawn or defeated", "#F6C4AE"),
             ("X", "Not attempted", "#7F7F7F")]
    fams = [(f, lab) for f, lab in FAMILIES.items() if any(c["family"] == f for c in cases)]
    labels = {"P": "Progressive taxes", "L": "Land and rent", "E": "Fuel and externalities",
              "B": "Integrated benefits", "C": "Comparison group"}
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9})
    fig, ax = plt.subplots(figsize=(7.2, 3.3), dpi=200)
    ys = list(range(len(fams)))[::-1]
    for y, (f, _) in zip(ys, fams):
        n = Counter(c["outcome"] for c in cases if c["family"] == f)
        left = 0
        for code, _lab, col in order:
            v = n.get(code, 0)
            if not v:
                continue
            ax.barh(y, v, left=left, height=0.56, color=col, edgecolor="white", linewidth=1.6)
            if v >= 3:
                dark = code in ("D", "R", "X", "N")
                ax.text(left + v / 2, y, str(v), ha="center", va="center", fontsize=8,
                        color="white" if dark else "#222222")
            left += v
        t = n.get("T", 0)
        ax.text(left + 0.8, y, f"{left}" + (f"  (+{t} too early to tell)" if t else ""), va="center", fontsize=8, color="#444444")
    ax.set_yticks(ys)
    ax.set_yticklabels([labels[f] for f, _ in fams])
    for sp in ("top", "right", "left"):
        ax.spines[sp].set_visible(False)
    ax.spines["bottom"].set_color("#BBBBBB")
    ax.tick_params(axis="y", length=0)
    ax.tick_params(axis="x", colors="#666666", length=3)
    ax.set_xlabel("Number of cases", color="#444444")
    ax.xaxis.grid(True, color="#E6E6E6", linewidth=0.6)
    ax.set_axisbelow(True)
    handles = [plt.Rectangle((0, 0), 1, 1, color=col) for _, _, col in order]
    ax.legend(handles, [lab for _, lab, _ in order], ncol=3, frameon=False, loc="upper center",
              bbox_to_anchor=(0.45, -0.2), fontsize=8, handlelength=1.2, columnspacing=1.4)
    xmax = max(sum(1 for c in cases if c["family"] == f) for f, _ in fams)
    ax.set_xlim(0, xmax * 1.22)
    (HERE / "figures").mkdir(exist_ok=True)
    out = HERE / "figures" / "fig1-outcomes.png"
    fig.savefig(out, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return out


def stats(cases):
    """Numbers quoted in the prose of the note, written to a file so they can be checked after a rebuild."""
    L = [f"# Catalogue statistics (generated)\n", counts(cases), ""]
    tried = [c for c in cases if c["outcome"] in "DERNW"]
    n = Counter(c["outcome"] for c in tried)
    L.append(f"Tried and decided (D, E, R, N, W): {len(tried)}. Durable {n['D']} ({pct(n['D'], len(tried))}), eroded {n['E']} "
             f"({pct(n['E'], len(tried))}), failed {n['R'] + n['N'] + n['W']} ({pct(n['R'] + n['N'] + n['W'], len(tried))}).")
    for scope, sub in (("UK", [c for c in tried if c["uk"]]), ("Other", [c for c in tried if not c["uk"]])):
        m = Counter(c["outcome"] for c in sub)
        L.append(f"- {scope}: {len(sub)} tried; durable {pct(m['D'], len(sub))}, eroded {pct(m['E'], len(sub))}, "
                 f"failed {pct(m['R'] + m['N'] + m['W'], len(sub))}")
    for f, label in FAMILIES.items():
        sub = [c for c in tried if c["family"] == f]
        m = Counter(c["outcome"] for c in sub)
        if sub:
            L.append(f"- {label}: {len(sub)} tried; durable {pct(m['D'], len(sub))}, eroded {pct(m['E'], len(sub))}, "
                     f"failed {pct(m['R'] + m['N'] + m['W'], len(sub))}")
    lives = sorted(c["ended"] - c["in_force"] for c in cases if c["outcome"] == "R" and c["in_force"] and c["ended"]
                   and c["ended"] >= c["in_force"])
    if lives:
        med = lives[len(lives) // 2]
        L.append(f"\nReversed reforms with both dates: {len(lives)}. Median life {med} years; "
                 f"{sum(1 for x in lives if x <= 2)} gone within 2 years, {sum(1 for x in lives if x <= 5)} within 5, "
                 f"{sum(1 for x in lives if x > 10)} lasted more than 10.")
    for key, label, values in FEATURES:
        L.append(f"\n{label} (tried and decided):")
        for v, vlabel in values:
            sub = [c for c in tried if c[key] == v]
            m = Counter(c["outcome"] for c in sub)
            if sub:
                L.append(f"- {v}: n={len(sub)}; D {m['D']}, E {m['E']}, R {m['R']}, N {m['N']}, W {m['W']}; "
                         f"durable {pct(m['D'], len(sub))}, failed {pct(m['R'] + m['N'] + m['W'], len(sub))}")
    for key in ("timing", "revenue_use"):
        L.append(f"\n{key} (tried and decided):")
        for v, k in Counter(c[key] for c in tried).most_common():
            sub = [c for c in tried if c[key] == v]
            m = Counter(c["outcome"] for c in sub)
            L.append(f"- {v or '(blank)'}: n={k}; durable {pct(m['D'], k)}, eroded {pct(m['E'], k)}, failed {pct(m['R'] + m['N'] + m['W'], k)}")
    L.append("\nSalience within each family (tried and decided), share durable:")
    for f, label in FAMILIES.items():
        bits = []
        for v in ("low", "medium", "high"):
            sub = [c for c in tried if c["family"] == f and c["salience"] == v]
            bits.append(f"{v} {pct(sum(c['outcome'] == 'D' for c in sub), len(sub))} (n={len(sub)})")
        L.append(f"- {label}: " + "; ".join(bits))
    L.append("\nRevenue use within fuel and externalities (tried and decided), share durable:")
    for v in ("general", "earmarked", "returned"):
        sub = [c for c in tried if c["family"] == "E" and c["revenue_use"] == v]
        L.append(f"- {v}: {pct(sum(c['outcome'] == 'D' for c in sub), len(sub))} (n={len(sub)})")
    L.append("\nMandate, UK and other (tried and decided), share durable:")
    for v in ("cross-party", "manifesto", "surprise"):
        a = [c for c in tried if c["mandate"] == v and c["uk"]]
        b = [c for c in tried if c["mandate"] == v and not c["uk"]]
        L.append(f"- {v}: UK {pct(sum(c['outcome'] == 'D' for c in a), len(a))} (n={len(a)}); "
                 f"other {pct(sum(c['outcome'] == 'D' for c in b), len(b))} (n={len(b)})")
    L.append("\nLife of reversed reforms by family (years in force):")
    for f, label in FAMILIES.items():
        lv = sorted(c["ended"] - c["in_force"] for c in cases if c["family"] == f and c["outcome"] == "R"
                    and c["in_force"] and c["ended"] and c["ended"] >= c["in_force"])
        if lv:
            L.append(f"- {label}: n={len(lv)}, median {lv[len(lv) // 2]}, within 2 years {sum(x <= 2 for x in lv)}, more than 10 years {sum(x > 10 for x in lv)}")
    ver = [c for c in tried if c["status"] in ("verified", "partly")]
    L.append("\nChecked or partly checked cases only (tried and decided), share durable:")
    for key, vals in (("salience", ("low", "medium", "high")), ("admin", ("ready", "partial", "not-ready"))):
        L.append(f"- {key}: " + "; ".join(f"{v} {pct(sum(c['outcome'] == 'D' for c in ver if c[key] == v), sum(1 for c in ver if c[key] == v))}" for v in vals))
    L.append("\nTier: " + ", ".join(f"tier {t}: {k}" for t, k in sorted(Counter(c['tier'] for c in cases).items())))
    L.append("Tier 3 cases: " + "; ".join(f"{c['id']} {c['name']}" for c in cases if c["tier"] == 3))
    out = HERE / "catalogue_stats.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    return out


def counts(cases):
    n = Counter(c["outcome"] for c in cases)
    st = Counter(c["status"] for c in cases)
    uk = sum(c["uk"] for c in cases)
    countries = len({c["country"].lower() for c in cases if region(c) != "Several regions"
                     and not re.search(r"union|area|oecd|g20|states$", c["country"].lower())} | {"united states"})
    return (f"The catalogue holds {len(cases)} cases from {countries} countries, {uk} of them from the United Kingdom. "
            f"Of the {len(cases)}, {n['D']} are coded durable, {n['E']} eroded, {n['R']} reversed, {n['N']} never implemented, "
            f"{n['W']} withdrawn or defeated, {n['X']} not attempted and {n['T']} too early to tell. "
            f"Dates and outcomes were checked against a source for {st['verified']} cases and partly checked for {st['partly']}; "
            f"{st['memory']} rest on the coder's knowledge and are marked for checking.")


def inject(blocks):
    text = QMD.read_text(encoding="utf-8")
    for name, body in blocks.items():
        pat = re.compile(rf"(<!-- BEGIN GENERATED: {re.escape(name)} -->\n).*?(<!-- END GENERATED: {re.escape(name)} -->)", re.S)
        if not pat.search(text):
            print(f"marker not found in qmd: {name}")
            continue
        text = pat.sub(lambda m: m.group(1) + body.rstrip() + "\n\n" + m.group(2), text)
    QMD.write_text(text, encoding="utf-8")


def main():
    cases, problems = load()
    print(f"{len(cases)} cases from {len(list((HERE / 'cases').glob('*.jsonl')))} files")
    for p in problems:
        print("  problem:", p)
    if "--check" in sys.argv:
        return
    print("wrote", write_csv(cases).name)
    x = write_xlsx(cases)
    if x:
        print("wrote", x.name)
    print("wrote", catalogue_doc(cases).name)
    f = figure(cases)
    if f:
        print("wrote", f.name)
    print("wrote", stats(cases).name)
    feat, tried = tbl_features(cases)
    if QMD.exists():
        inject({
            "counts": counts(cases),
            "outcome-by-family": tbl_outcome_by_family(cases) + "\n\n: Cases in the first catalogue, by family and outcome. "
                "D durable, E eroded, R reversed, N never implemented, W withdrawn or defeated, X not attempted, "
                "T too early to tell {#tbl-outcomes}",
            "features": feat + f"\n\n: Share of reforms that lasted, by design feature, among the {tried} cases that a government "
                "tried and whose fate is known. Failed means reversed, never implemented, withdrawn or defeated. "
                "Features with fewer than three cases are left out {#tbl-features}",
            "hypotheses": tbl_hyp(cases) + "\n\n: Cases coded as supporting or contradicting each hypothesis {#tbl-tally}",
            "annex": index(cases),
        })
        print(f"updated {QMD.name} ({tried} tried-and-decided cases in the feature table)")


if __name__ == "__main__":
    main()
