# Common brief: case catalogue of tax and benefit reform attempts

## What this is for

An economist (the author) is writing "Real World Tax Theory, Part 3: the transition". The question is:
**why do good tax reforms fail politically, and what did the ones that succeeded do differently?**

The evidence base is a catalogue of reform attempts in four families, plus a comparison group:

- **P** Progressive taxes: income tax and top rates, wealth tax, inheritance and estate tax, capital gains, capital levies.
- **L** Land and rent: property tax, land value tax, betterment and development charges, resource rent taxes, windfall taxes.
- **E** Fuel and externalities: fuel duty, carbon prices, fuel subsidy removal, road and congestion pricing, other corrective taxes (sugar, alcohol, bags, landfill).
- **B** Integrated benefits reform: tax-benefit integration, tax credits, negative income tax, universal credit, pensions, social insurance, social care funding.
- **C** Comparison group: broad-based taxes that were introduced successfully or not (VAT/GST), and exemplary reform processes.

The catalogue must include failures: reforms that were reversed, enacted but never implemented, withdrawn, defeated,
or recommended by an official review and never attempted. Failures and non-events matter as much as successes.

You are one of eight research agents. Each has a domain and a first-pass list of cases. Your job is to
**verify, correct, code and extend** your list. You have been given the list from memory; treat every date and
claim in it as unverified until you check it. Add important cases that are missing. Drop a case only if it did not happen.

## Hard rules

1. **Never invent** a fact, date, figure, quotation or source. If you cannot check something, say so in the `status` field.
2. Prefer primary and authoritative sources: legislation.gov.uk, Hansard (api.parliament.uk/historic-hansard, hansard.parliament.uk),
   House of Commons Library briefings, HM Treasury, OBR, NAO, IFS, Institute for Government, OECD, IMF, World Bank, national finance
   ministries, peer-reviewed articles, standard histories. Wikipedia is acceptable to find dates, but then say "Wikipedia" in the source.
3. **Budget your searches.** The session has a limit on web searches that earlier agents exhausted. Aim for at most about
   45 searches and 30 page fetches. Spend them on (a) dates and outcomes you are unsure of, (b) the "why" for the 10–12 most
   important cases, (c) key literature. Do not search for what you know securely; mark such rows `status: "memory"`.
4. **Write your output file as you go** (append in batches of 5–8 cases) so that partial work survives if you are cut off.
5. Do not put the author's name, email or project in any search query or request to an outside service.
6. Facts already checked for Part 1 are in `/home/user/writing/B Theory and Research/2.4.RealWorldTaxTheory/5.Notes/`
   (grep there before searching: Pittsburgh, Proposition 13, Denmark land tax, carbon taxes, Olson, Fernandez–Rodrik, Pillar Two, etc.).
7. Do not edit anything in `/home/user/writing`. Write only to `/tmp/claude-0/s/734835348036/scratchpad/research3/`.
8. US English. Plain words. No em-dashes in the text fields.

## Output files (replace AGENT with your agent code, e.g. UK-L)

### 1. `/tmp/claude-0/s/734835348036/scratchpad/research3/AGENT-cases.jsonl`

One JSON object per line, one line per case. Fields:

| field | content |
|---|---|
| `id` | AGENT code plus a two-digit number, e.g. `UK-L-07` |
| `family` | `P`, `L`, `E`, `B` or `C` |
| `sub` | short subfamily: e.g. `income tax`, `wealth tax`, `inheritance`, `capital gains`, `capital levy`, `property tax`, `land value tax`, `betterment`, `resource rent`, `windfall`, `fuel duty`, `carbon price`, `fuel subsidy`, `road pricing`, `corrective tax`, `tax-benefit integration`, `tax credits`, `benefit`, `pensions`, `social care`, `VAT` |
| `country` | country name; add the sub-national unit in `name` if relevant |
| `name` | short name a reader would recognize, e.g. "Community charge (poll tax)" |
| `instrument` | one line: what the measure was (rate, base) |
| `proposed` | year first proposed by a government or official review (integer) |
| `in_force` | year it took effect, or `null` if never |
| `ended` | year repealed, suspended or replaced, or `null` if still in force / not applicable |
| `outcome` | one code from the list below |
| `what` | what happened, 50 words at most, with the key dates and numbers |
| `why` | the main reasons the sources give for the success or failure, 50 words at most; attribute contested judgments ("IFS found", "Butler et al. argue") |
| `losers` | who lost: `organized` (firms, a sector, landowners, a profession), `group` (an identifiable set of households, e.g. farmers, pensioners, tenants), `mass-visible` (many households, each seeing a cash loss), `mass-hidden` (many households, loss embedded or withheld), `top` (the rich few) |
| `salience` | `high`, `medium` or `low`: how visible the payment is to the payer (annual bill or pump price = high; withheld or embedded = low) |
| `package` | `add` (pure new burden), `swap` (another tax cut or replaced, or revenue returned), `cut`, `restructure` |
| `protection` | `none`, `partial` or `full`: transitional relief, phase-in, grandfathering, exemptions or compensation for losers |
| `mandate` | `manifesto`, `crisis`, `external` (IMF, EU, creditor), `referendum`, `cross-party`, `surprise`, `court`, `none` |
| `timing` | `war`, `crisis`, `honeymoon` (first two years of a government), `mid-term`, `late-term` |
| `admin` | `ready`, `partial`, `not-ready`: was the administration (valuation, IT, data) able to deliver it? |
| `revenue_use` | `general`, `earmarked`, `returned` (dividends or offsetting cuts), `n/a` |
| `hyp` | list of hypothesis codes the case bears on, each with a sign, e.g. `["H2+","H6+","H11-"]` (+ supports, - contradicts); see the list below |
| `sources` | list of 1–3 strings, each "Author or body (year), short title, URL" |
| `status` | `verified` (dates and outcome checked against a source this session), `partly` (some checked), `memory` (not checked; from your own knowledge) |
| `pair` | optional: the id or name of a natural comparison case (a success matched with a failure that differs in one main respect) |
| `tier` | `1` (catalogue row only), `2` (deserves a two-page structured brief), `3` (UK only: deserves a deep archival case study) |

Validate before you finish: every line must parse as JSON (run `python3 -c "import json,sys; [json.loads(l) for l in open(sys.argv[1]) if l.strip()]" FILE`).

### Outcome codes

- `D` **Durable**: in force and working broadly as designed ten years on (or still in force if newer than that and not under threat: use `T` if in doubt).
- `E` **Eroded**: still on the statute book but hollowed out: frozen values, unindexed thresholds, suspended escalators, accumulated reliefs.
- `R` **Reversed**: implemented, then repealed or replaced.
- `N` **Never implemented**: enacted (or formally announced with legislation) but repealed or abandoned before it took effect.
- `W` **Withdrawn or defeated**: proposed by a government (budget, white paper, bill, referendum) and withdrawn, voted down or struck down by a court.
- `X` **Not attempted**: recommended by an official commission or review, and never proposed by government.
- `T` **Too early to tell**: in force for under five years or currently contested.

### Hypotheses (tag cases with these codes)

Who loses
- `H1` Concentrated, organized losers (an industry, landowners, a profession) block or hollow out a reform unless they are bought off, exempted, or lack public sympathy and an exit threat.
- `H2` A reform that creates many identifiable household losers in cash terms on a known date fails or is reversed, even when it is progressive on average.
- `H3` Salience: a tax paid in a visible lump (annual bill, pump price) is more fragile than a tax that is withheld or embedded in prices.

How it is packaged
- `H4` Swap beats add: a reform packaged with a visible cut in another tax, or with revenue visibly returned, survives better than a pure addition.
- `H5` Gradualism and protection: pre-announced phase-ins and transitional protection help; cliff edges fail. (Counter-claim: a long phase-in exposes the reform to reversal before it is complete.)
- `H6` Valuation shock: property and land taxes fail at revaluation; frequent or automatic revaluation survives; postponed revaluation leads to erosion or revolt.
- `H7` Escalators break at price peaks: automatic indexation and pre-set rate ladders are suspended when the underlying price spikes.

When
- `H8` Windows: war, fiscal crisis, external conditionality and the first year of a government open windows; reforms tried outside them fail.
- `H9` Mandate and trust: a manifesto mandate or a won referendum protects a reform; a surprise or a broken promise dooms it.
- `H10` Experience effect: opposition peaks just before implementation and falls afterwards; trial-then-vote beats vote-then-trial.

Institutions
- `H11` Reversal cycle: a reform passed by one party over the other's opposition is repealed at the next change of government unless it has bedded in; cross-party commissions and consensus processes produce durable reform.
- `H12` Administrative readiness: a reform that outruns the state's capacity (valuation, IT, real-time data) fails whatever its merits.

The story
- `H13` Naming: the opponents' label sticks ("poll tax", "death tax", "dementia tax", "bedroom tax") and frames the fight.
- `H14` Fairness sequencing: burdens on the many are accepted only when the top is seen to pay too; a cut for the rich alongside a rise for the many is toxic.
- `H15` Revenue use: visible local earmarking helps (congestion charge to buses); national dividends help less than economists expect.

Afterwards
- `H16` Erosion by neglect: the commonest failure is not repeal but freeze (unindexed thresholds, frozen valuations, accumulating reliefs).

If a case suggests a mechanism not on this list, say so in your notes file.

### 2. `/tmp/claude-0/s/734835348036/scratchpad/research3/AGENT-notes.md`

Short (800 words at most):
- **Matched pairs**: the five best success/failure pairs in your domain, one line each on what differs.
- **Surprises**: up to five checked facts that contradict what a well-read economist would assume, or corrections to the first-pass list.
- **Best sources**: the five to eight most useful books, articles or official reports for your domain, checked to exist (full reference).
- **Gaps**: what you could not verify.

### 3. `/tmp/claude-0/s/734835348036/scratchpad/research3/AGENT.bib`

BibTeX entries for the key literature and official reports you checked (10–25 entries). Keys in the form `Cox1984Adversary`
(author, year, one word). Add a `note = {verified 10 Dec 2026: ...}` field saying what you checked, or `note = {UNVERIFIED: ...}`.
Do not write a bib entry for every web page: put ordinary web sources in the `sources` field of the case instead.

## Your final message

Reply with under 200 words: how many cases you wrote, how many are verified / partly / memory, the three most important
findings, and anything that went wrong. The files are the deliverable.
