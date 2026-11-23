"""Recreate the synthetic fixture byte-for-byte using only Python stdlib."""
import hashlib
import json
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"


def main():
    DATA.mkdir(exist_ok=True)
    # SHA-256 blocks avoid dependence on a random implementation or external data.
    bases = "ACGT"
    raw = b"".join(hashlib.sha256(f"aves-sdet-v1:{i}".encode()).digest()
                   for i in range(125))
    reference = "".join(bases[x % 4] for x in raw)
    (DATA / "ref.fa").write_text(
        ">synthetic_4kb\n" + "\n".join(reference[i:i+80] for i in range(0, 4000, 80)) + "\n")
    complement = str.maketrans("ACGT", "TGCA")
    mates = [[], []]
    truth = []
    for number, start in enumerate([200, 1000, 2000, 3000], 1):
        name = f"pair{number:02}"
        fragment = reference[start:start+300]
        sequences = [fragment[:100], fragment[-100:].translate(complement)[::-1]]
        for mate, sequence in enumerate(sequences, 1):
            mates[mate-1].append(f"@{name}/{mate}\n{sequence}\n+\n{'I'*100}\n")
        truth.append({"name": name, "r1_start_1based": start+1,
                      "r2_start_1based": start+201, "r1_reverse": False,
                      "r2_reverse": True, "cigar": "100M"})
    for i, records in enumerate(mates, 1):
        (DATA / f"R{i}.fastq").write_text("".join(records))
    (DATA / "expected.json").write_text(json.dumps({
        "reference": "synthetic_4kb", "reference_length": 4000,
        "read_length": 100, "fragment_length": 300, "pairs": truth
    }, indent=2) + "\n")


if __name__ == "__main__":
    main()
