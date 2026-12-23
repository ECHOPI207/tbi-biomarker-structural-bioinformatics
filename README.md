# TBI Biomarkers — Structural Bioinformatics

[![CI](https://github.com/ECHOPI207/tbi-biomarker-structural-bioinformatics/actions/workflows/ci.yml/badge.svg)](https://github.com/ECHOPI207/tbi-biomarker-structural-bioinformatics/actions/workflows/ci.yml)

Analysis data behind the peer-reviewed study of the three clinically used traumatic brain
injury (TBI) biomarkers **GFAP**, **S100B** and **UCHL-1**: conserved regions, phylogenetics,
domains, secondary structure, 3D modeling with quantitative evaluation, motifs and
post-translational modifications.

## Publication

Mohamed MM, El-Absawy EA, Ahmed HM, Hasan ME. **Integration of proteomics and bioinformatics
in traumatic brain injury biomarker discovery.** *BioTechnologia* 2025;106(2):123–150.
DOI: [10.5114/bta/202470](https://doi.org/10.5114/bta/202470) · Published 5 June 2025 ·
Indexed in PubMed Central

M.Sc. thesis, Genetic Engineering and Biotechnology Research Institute, University of Sadat City.

## Contents

| Path | What it holds |
|---|---|
| `sequences/ncbi_refseq.fasta` | The three query sequences as analyzed: GFAP NP_002046.1, S100B NP_006263.1, UCHL-1 NP_004172.2 (NCBI RefSeq) |
| `data/conserved_regions.csv` | Conserved segments per protein with consensus sequences, lengths and average entropy (BioEdit alignments) |
| `data/secondary_structure.csv` | PredictProtein secondary-structure, disorder, B-value and binding-region residue ranges |
| `data/motifs.csv` | MotifScan / MotifFinder / SMART / CD-Search / PROSITE / SUPERFAMILY / SCOP / CATH hits with positions and E-values |
| `data/evaluation.csv` | 3D model evaluation scores across servers (RMSD, TM-score, C-score, QMEAN, clash score) |
| `results_summary.md` | Headline results as reported in the paper, in one table |

The full working archive (per-server outputs, alignments, model files) is retained by the
author; this repository carries the curated analysis tables behind the published results.

## Methods in brief

1. **Sequences** — NCBI RefSeq accessions above.
2. **Conserved regions** — multiple sequence alignment in BioEdit 7.2.
3. **Phylogenetics** — MEGA11, maximum likelihood (JTT), neighbor-joining and UPGMA, 42 sequences per protein.
4. **Domains** — NCBI CDD, ThreaDom, ProDom.
5. **Secondary structure** — PredictProtein and JPred (plus PSIPRED/SOPMA-family comparisons).
6. **3D models** — AlphaFold, I-TASSER, SWISS-MODEL, Phyre2, GalaxyWEB, Robetta; refinement with GalaxyRefine/ModRefiner/3Drefine.
7. **Evaluation** — RMSD, TM-score, C-score, QMEAN, MolProbity, clash score, PROCHECK.
8. **Motifs & PTMs** — MotifFinder, MotifScan, SMART, PROSITE.

## Key findings

- GFAP and S100B are helix-dominant (65% and 67% α-helix); UCHL-1 is balanced (41% helix, 18% β-strand, 41% coil).
- 3D model evaluation: the TM-scores in `data/evaluation.csv` run from 0.10 to 0.62 across all
  100 server/refinement combinations. AlphaFold scores 0.219–0.240 for GFAP, 0.413–0.419 for
  S100B and 0.181–0.183 for UCH-L1, and is not the highest-scoring server in any of the three
  blocks (GFAP: Phyre2 0.619; S100B: ORION 0.595; UCH-L1: GalaxyWEB 0.187). See the note on
  TM-scores below.
- GFAP's Filament and DUF1664 motifs support roles in axonal transport and synaptic plasticity;
  S100B's S100/ICaBP calcium-binding domain links it to post-TBI neuroinflammation;
  UCHL-1's Peptidase_C12 motif clarifies its dual protective/pathogenic impact.

## Note on the TM-scores

Earlier versions of this README and of `results_summary.md` stated that AlphaFold ranked best
and that its TM-scores exceeded 0.99. Both statements are contradicted by `data/evaluation.csv`
in this repository, whose highest TM-score of any server, protein or refinement step is 0.619.
The published paper's Table 7 reports different TM-scores again. That discrepancy between the
table and this data file is not resolved here, and no number in it should be quoted as a
validation score until it is: the values in this repository are agreement between predicted
models, with no experimental reference structure, so they do not measure accuracy against a
native fold in any case.

## This repository and the reanalysis

This repository holds the thesis-era analysis data behind the published paper, as it was
produced. The later, code-first recomputation lives in
[tbi-biomarker-structural-reanalysis](https://github.com/ECHOPI207/tbi-biomarker-structural-reanalysis),
which was done after the MSc finished and recalculates the numbers from the sequences and
structures rather than transcribing server output. Where the two disagree, the reanalysis
shows its working.

## Citation

If you use these data, please cite the paper above.
