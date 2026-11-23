"""Environment readiness check, separate from the candidate's pytest assignment."""
import hashlib
import json
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def main():
    started = time.monotonic()
    for relative, expected_hash in json.loads((ROOT / "SHA256SUMS.json").read_text()).items():
        actual = hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()
        if actual != expected_hash:
            raise RuntimeError(f"Checksum mismatch: {relative}")
    import pytest
    import pysam
    bwa = ROOT / "bin/bwa"
    with tempfile.TemporaryDirectory(prefix="aves-sdet-smoke-") as tmp:
        work = Path(tmp)
        reference = work / "ref.fa"
        shutil.copy2(ROOT / "data/ref.fa", reference)
        subprocess.run([str(bwa), "index", str(reference)], check=True,
                       capture_output=True, timeout=15)
        sam = work / "aligned.sam"
        # A separate Python process bounds the unchanged run_child implementation.
        cmd = shlex.join([str(bwa), "mem", "-t", "1", str(reference),
                          str(ROOT / "data/R1.fastq"), str(ROOT / "data/R2.fastq")])
        cmd += " > " + shlex.quote(str(sam))
        child_code = ("import AODDB,sys; result=AODDB.run_child(sys.argv[1],verbose=False); "
                      "assert result == '', repr(result)")
        subprocess.run([sys.executable, "-c", child_code, cmd], cwd=ROOT,
                       check=True, timeout=15)
        truth = json.loads((ROOT / "data/expected.json").read_text())
        expected = {p["name"]: p for p in truth["pairs"]}
        observed = set()
        with pysam.AlignmentFile(str(sam), "r") as alignment:
            if alignment.references != (truth["reference"],) or alignment.lengths != (4000,):
                raise RuntimeError("Unexpected SAM reference")
            for read in alignment:
                key = (read.query_name, 1 if read.is_read1 else 2)
                pair = expected[read.query_name]
                mate = key[1]
                if (key in observed or not read.is_paired or read.is_unmapped
                        or read.is_secondary or read.is_supplementary
                        or read.reference_start+1 != pair[f"r{mate}_start_1based"]
                        or read.is_reverse != pair[f"r{mate}_reverse"]
                        or read.cigarstring != pair["cigar"]):
                    raise RuntimeError(f"Unexpected alignment: {read}")
                observed.add(key)
        if observed != {(name, mate) for name in expected for mate in (1, 2)}:
            raise RuntimeError("Missing or extra reads")
    print(f"READY: BWA 0.7.18, 4 pairs / 8 exact alignments, empty redirected stdout; "
          f"pytest {pytest.__version__}, pysam {pysam.__version__}; "
          f"{time.monotonic()-started:.2f}s")


if __name__ == "__main__":
    main()
