# Results summary (as reported in BioTechnologia 2025;106(2):123–150)

## Secondary structure (PredictProtein)

| Protein | α-helix | β-strand | Coil | Confidence |
|---|---|---|---|---|
| GFAP | 65% (281 residues) | 6% (25) | 28% (120) | 86% |
| S100B | 67% (63) | 0% | 33% | 87.5% |
| UCHL-1 | 41% (91) | 18% (40) | 41% (92) | 80.4% |

Solvent accessibility (buried): GFAP 63.89%, S100B 66.30%, UCHL-1 57.40%.

## Conserved regions

- GFAP: 5 conserved segments · S100B: 1 · UCHL-1: 5 (details in `data/conserved_regions.csv`)

## Phylogenetics (MEGA11, maximum likelihood, JTT; 42 sequences per protein)

| Protein | Log-likelihood |
|---|---|
| GFAP | −2493.154 |
| S100B | −516.110 |
| UCHL-1 | −1195.037 |

## Domains (NCBI CDD)

| Protein | Domain | Residues | E-value |
|---|---|---|---|
| GFAP | pfam00038 (intermediate filament) | 68–376 | 1.12e-127 |
| GFAP | pfam04732 | 4–66 | 2.51e-08 |
| S100B | cd05027 (S100/ICaBP calcium-binding) | 2–89 | 1.68e-47 |
| UCHL-1 | cd09616 (Peptidase_C12) | 5–219 | 3.16e-127 |

## 3D modeling

- TM-scores in `data/evaluation.csv` span 0.10 to 0.62 over all 100 server/refinement combinations. AlphaFold: GFAP 0.219–0.240, S100B 0.413–0.419, UCH-L1 0.181–0.183. The highest score in each block belongs to another server (GFAP: Phyre2 0.619; S100B: ORION 0.595; UCH-L1: GalaxyWEB 0.187), so AlphaFold did not rank best on TM-score here.
- An earlier version of this file said AlphaFold scored TM-score > 0.99. No value in `data/evaluation.csv` is above 0.619, and the published Table 7 reports different TM-scores again; the discrepancy is unresolved. These are TM-align agreements between predicted models with no experimental reference structure, so they do not measure accuracy against a native fold either way.
- GFAP: AlphaFold QMEAN Z-score 0.89; I-TASSER C-score −3.23 (full length).
- S100B: AlphaFold QMEAN 0.79 ± 0.09; I-TASSER C-score 0.06.
- UCHL-1: AlphaFold RMSD 3.36 Å after refinement; I-TASSER C-score 1.51 (Domain 1).
- SWISS-MODEL QMEAN: GFAP 0.86/0.27/0.69; S100B 0.81/0.80/0.81; UCHL-1 0.86/0.87.

## Motifs and PTMs

| Protein | Protein-binding motifs | PTMs |
|---|---|---|
| GFAP | 4 | 2 |
| S100B | 8 | 3 |
| UCHL-1 | 1 | 1 |
