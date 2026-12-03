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

- AlphaFold and I-TASSER ranked best by RMSD, TM-score and C-score.
- AlphaFold models scored TM-score > 0.99 in model-quality assessment (TM-align agreement among top-ranked predicted models; no experimental reference structure was used, so this is model–model agreement, not validation against a native structure).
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
