"""Fetch the three RefSeq protein sequences from NCBI E-utilities (reproduces sequences/ncbi_refseq.fasta)."""
import urllib.request

ACCESSIONS = ["NP_002046.1", "NP_006263.1", "NP_004172.2"]  # GFAP, S100B, UCHL-1

def main():
    ids = ",".join(ACCESSIONS)
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=protein&id={ids}&rettype=fasta&retmode=text"
    text = urllib.request.urlopen(url, timeout=60).read().decode()
    with open("sequences/ncbi_refseq.fasta", "w") as f:
        f.write(text)
    print(f"Wrote {len(ACCESSIONS)} sequences")

if __name__ == "__main__":
    main()
