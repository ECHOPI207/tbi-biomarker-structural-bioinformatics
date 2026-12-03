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
