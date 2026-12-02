# Written Report

**Owner:** Ei Htoo Khaing
**Length:** 4–6 pages, PDF or Word
**Due:** Sunday, December 13, 2026, 11:59 PM ET

Put the final file here as `report/BDA500_Project2_Coffee_Quality_Report.pdf` (or `.docx`).

## Outline (required sections)

1. **Problem Statement**: classify coffee beans into Low / Medium / High quality tiers from origin and coffee features; why it matters (buyers, importers, quality control).
2. **Data**: source, size, data dictionary summary, quality issues, tier cut-offs, leakage decision.
3. **Methods**
   - Preprocessing: cleaning, imputation, encoding, scaling, stratified split
   - Baseline MLP (Q7) and training setup (loss, optimizer, seed)
   - Experiment design: the three parameter matrices (Architecture / Optimization / Regularization)
4. **Results**: one subsection per member, with their figures:
   - Architecture & Capacity (James): loss curves, validation accuracy bar chart
   - Optimization & Solvers (Michelle): convergence graphs, training time vs. accuracy table
   - Regularization & Training (Ei Htoo): overfitting diagnostics, regularization impact
   - Model A vs. Model B and final test-set metrics (Q14–Q15)
5. **Interpretation**: what worked, why, and the trade-offs.
6. **Limitations**: data size, grader/country bias, class balance, leakage choices.
7. **Monitoring Plan**: how the model would be monitored in production (data drift by country/harvest year, per-tier recall, periodic re-audit).
8. **Contribution Record**: copy the table from [`../CONTRIBUTIONS.md`](../CONTRIBUTIONS.md).
9. **Individual Reflections**: each member's 5 answers, with names (from [`../reflections/`](../reflections/)).

## What I need from teammates

| From | What | By |
|---|---|---|
| James Nguyen | Architecture figures (PNG in `results/figures/`), best config, 1 paragraph of findings | Dec 10 |
| Michelle Cong | Optimizer figures, training time vs. accuracy table, best config, 1 paragraph of findings | Dec 10 |
| Everyone | Individual reflection answers in `reflections/<Name>.md` | Dec 12 |
