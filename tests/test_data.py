"""Verification tests for the TBI biomarker structural-bioinformatics data package."""
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[1]

def read_fasta():
    seqs, name = {}, None
    for line in (ROOT / "sequences/ncbi_refseq.fasta").read_text().splitlines():
        if line.startswith(">"):
            name = line[1:].split()[0]; seqs[name] = ""
        elif name:
            seqs[name] += line.strip()
    return seqs

def test_three_refseq_proteins():
    seqs = read_fasta()
    assert set(seqs) == {"NP_002046.1", "NP_006263.1", "NP_004172.2"}

def test_sequence_lengths():
    seqs = read_fasta()
    assert len(seqs["NP_002046.1"]) == 432   # GFAP
    assert len(seqs["NP_006263.1"]) == 92    # S100B
    assert len(seqs["NP_004172.2"]) == 223   # UCHL-1

def test_sequences_are_protein():
    for s in read_fasta().values():
        assert set(s) <= set("ACDEFGHIKLMNPQRSTVWY")

def test_data_tables_parse():
    for f in ["motifs.csv", "evaluation.csv", "secondary_structure.csv", "conserved_regions.csv"]:
        rows = list(csv.DictReader(open(ROOT / "data" / f)))
        assert len(rows) >= 3, f

def test_secondary_structure_sums():
    rows = list(csv.DictReader(open(ROOT / "data/secondary_structure.csv")))
    for r in rows:
        vals = [float(v) for k, v in r.items() if "pct" in k.lower() or "%" in k]
        if len(vals) >= 3:
            assert abs(sum(vals[:3]) - 100) < 2.0, r

def test_citation_present():
    readme = (ROOT / "README.md").read_text()
    assert "10.5114/bta/202470" in readme


def tm_scores_by_protein():
    """TM SCORE column of data/evaluation.csv, grouped by protein block.

    The file carries one block per protein, each with a two-row merged header; the
    TM SCORE column is the twelfth field.
    """
    def key(value):
        return (value or "").replace(" ", "").replace("-", "").upper()

    labels = {"GFAP": "GFAP", "S100B": "S100B", "UCHL1": "UCH-L1"}
    scores, protein = {}, None
    rows = list(csv.reader((ROOT / "data/evaluation.csv").read_text().splitlines()))
    for row in rows:
        if not row:
            continue
        if key(row[0]) in labels:
            protein = labels[key(row[0])]
            continue
        if len(row) > 2 and (row[2] or "").strip() == "GDT-HA":
            continue
        if protein and len(row) > 11:
            try:
                scores.setdefault(protein, []).append(float((row[11] or "").strip()))
            except ValueError:
                continue
    return scores


def test_no_tm_score_claims_above_the_data():
    """The README once said AlphaFold TM-scores exceeded 0.99. Nothing here is near that."""
    scores = tm_scores_by_protein()
    assert set(scores) == {"GFAP", "S100B", "UCH-L1"}
    assert sum(len(v) for v in scores.values()) == 100
    assert max(max(v) for v in scores.values()) < 0.62


def test_readme_does_not_claim_alphafold_ranked_best():
    readme = (ROOT / "README.md").read_text()
    assert "TM-scores exceeded 0.99" not in readme.split("## Note on the TM-scores")[0]
