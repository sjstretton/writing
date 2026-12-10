# 2.5 A Tax Needs a Government That Can Collect It and Wants To

**Status:** Theory and Research Note No. 2.5, v0.1 (10 December 2026). Part 2 of *Real World Tax Theory* (note 2.4); Part 3 is note 2.6. New research awaiting Stephen's review; not on the website; not peer-reviewed.

**Question.** What does a tax system have to look like to survive open borders?

**Answer.** A tax works only where the government that levies it is able to collect it (the base cannot leave or hide) and gains by collecting it (it keeps the revenue and does not lose the base to a rival). The avoidance elasticity belongs to a government and the connection it uses (residence, source or destination), not to a base. Matching each base to the connection that passes both tests gives land and consumption the main load, and for wealth a reverse wealth tax: tax assets that sit in the country, land first, whoever owns them, with a large allowance for each resident. What has spread since 2010 is unilateral cooperation: rules one large jurisdiction applied alone, with relief for the same tax paid at home, that others gained by copying (VAT at destination, account reporting, the minimum tax, the border carbon adjustment). The European Union is the main actor, and climate policy has the same structure.

## Files

| File | What |
|---|---|
| `BasisOfTax.qmd` | Master of the note (v0.1, about 9,500 words, 23 pages) |
| `BasisOfTax.docx`, `.pdf` | The note in the house format |
| `BasisOfTax.bib` | References cited in the note (96), built by the merge script below |
| `2.Source/make_figures.py`, `2.Source/figures/` | Figure 1 (a top-up rule moves a low-tax jurisdiction's best rate to the floor) and Figure 2 (standard against reverse wealth tax). Both are stylized calculations, not data |
| `5.Notes/Framework.bib` | The framework literature and legal sources |
| `5.Notes/EvidenceCheck-2026-12-10-WR.md`, `.bib` | Evidence check: wealth, residence and location (Norway, France, Switzerland, precedents for a resident allowance, the law) |
| `5.Notes/EvidenceCheck-2026-12-10-PI.md`, `.bib` | Evidence check: profit, information and the European Union |
| `5.Notes/EvidenceCheck-2026-12-10-CD.md`, `.bib` | Evidence check: carbon at destination and the response to the border carbon adjustment |
| `5.Notes/EvidenceBrief.md` | The brief given to each evidence check |

Each evidence file marks every figure as `verified` (read at the source on 10 December 2026), `partly` (a search result or secondary source) or `memory` (not checked). The files hold more than the note uses, including the evidence against.

## Build and render

From this folder:

```bash
python3 2.Source/make_figures.py
```

```bash
python3 ../2.4.RealWorldTaxTheory/2.Source/merge_bib.py BasisOfTax.qmd BasisOfTax.bib 5.Notes/*.bib ../2.4.RealWorldTaxTheory/RealWorldTaxTheory.bib "../../C Finance and Policy/2.OtherTaxAndFiscalPolicy/2.1.RentTax/RentTax.bib" "../../C Finance and Policy/1.CarbonPricing/1.1.OpenEconomyCarbonPricing/OpenEconomyCarbonPricing.bib" "../../C Finance and Policy/1.CarbonPricing/1.3.CarbonConsumptionTax/CarbonConsumptionTax.bib" "../../C Finance and Policy/1.CarbonPricing/1.4.IronSteelCBAM/IronSteelCBAM.bib" ../2.6.TaxTransitions/TaxTransitions.bib
```

After merging, write the author "Kleven, Henrik Jacobsen" as "Kleven, Henrik" throughout `BasisOfTax.bib`, or the citations print with initials. Then render as for notes 2.4 and 2.6 (see the README of 2.6). The formulas are written as plain text, not LaTeX, because the route used here (pandoc to Word, LibreOffice to PDF) drops Word equations from the PDF.

## Open items for Stephen

1. **The reading of the brief.** "A tax issuer who is also incentivised" is written as two tests, *able* and *willing*. Willing covers three things: the government keeps the revenue, does not lose the base to a rival, and its decision-makers gain. Say if you meant something narrower.
2. **"Unilateral cooperation" is used as the name of the method** (section 6): a rule applied alone, with relief for tax paid at home, that others gain by copying. The norm and the race to the top are described as its second stage. Check that this matches your usage.
3. **The reverse wealth tax is not costed.** The \$1 million allowance and the 1 percent rate are illustrations. No revenue, incidence or land-price estimate is given. The earlier versions (in *Plucked!* and paper 2.1) paid the allowance out to residents below it; here it is a threshold and the payment is an option, because at \$1 million a payment would be expensive.
4. **The evidence on exit cuts against the strong claim.** Norway lost about 2 percent of wealth tax revenue to leavers (Ring 2026, a working paper seen only through its abstract). The note says a residence wealth tax is possible with an exit charge and reporting, and that the argument is about which connection asks least of the state.
5. **Not checked at the source on 10 December 2026**, and used in the note:
   - Dates on which low-tax jurisdictions adopted the 15 percent tax (Ireland, Switzerland, Singapore, Hong Kong, United Arab Emirates, Bermuda, Bahrain, Jersey, Guernsey, Isle of Man): from memory.
   - Madrid restoring its wealth tax after Spain's solidarity tax of 2022: from memory.
   - Luxembourg as the place of establishment for sellers of digital services before 2015: from memory.
   - *Welte* (C-181/12) and the US estate tax figure of \$60,000: from memory. *D.* (C-376/03): the judgment's operative paragraphs were not read; commentary only.
   - Singapore's 60 percent stamp duty, the Australian surcharges, England's 2-point surcharge and the tax on homes held by companies: from memory.
   - The FATCA dates and the 30 percent withholding: from memory.
   - The 175 countries with a VAT: from the 2024 OECD edition, from memory.
   - Implementing Regulation (EU) 2026/2498 on the deduction for carbon prices paid abroad: one secondary source. The note cites Article 9 of the regulation and does not rely on the implementing act.
   - The UK average house price (£273,000, July 2026): a search result, release not opened.
   - The United Kingdom dropping a charge on leavers in 2025: one trade-press report.
6. **Left out because unverified:** the content of the UK Budget of October 2026 (one law-firm page), the December 2026 agreement on downstream goods in the border carbon adjustment, and revenue estimates for that mechanism.
7. **Fairness between countries is not treated.** Destination moves revenue toward consuming countries, and the minimum tax pays its top-up to the low-tax jurisdiction. Section 10 states this and stops there.
8. **Number and place.** 2.5 fills the number held for Part 2. The three notes have also been edited into one continuous paper (`../2.4.RealWorldTaxTheory/RealWorldTaxTheoryParts1to3.qmd`, v0.2, with a six-page summary). That paper is now edited by hand: a change here is not carried over to it. Decide which form to keep.
