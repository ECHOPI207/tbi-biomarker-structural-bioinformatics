# Predicted structures

The paper's structural models were assessed with AlphaFold, I-TASSER and SWISS-MODEL
(RMSD, TM-score, C-score, QMEAN). AlphaFold models scored TM-score > 0.99 in
model-quality assessment — TM-align agreement among top-ranked predicted models.
No experimental reference structure was used as a TM-score target, so this is
model–model agreement, not validation against a native structure.

Reference AlphaFold DB entries for the three proteins:
- GFAP (UniProt P14136): https://alphafold.ebi.ac.uk/entry/P14136
- S100B (UniProt P04271): https://alphafold.ebi.ac.uk/entry/P04271
- UCHL-1 (UniProt P09936): https://alphafold.ebi.ac.uk/entry/P09936

Model evaluation tables: ../data/evaluation.csv
Secondary-structure assignments: ../data/secondary_structure.csv
Conserved regions: ../data/conserved_regions.csv
Motifs and PTMs: ../data/motifs.csv
