"""Ready-to-use alignment setup; no changes needed for the exercises."""
from pathlib import Path
import shlex
import shutil
import subprocess

import pytest

from AODDB import run_child

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def alignment_command(tmp_path):
    reference = tmp_path / "ref.fa"
    shutil.copyfile(ROOT / "data/ref.fa", reference)
    subprocess.run(
        [str(ROOT / "bin/bwa"), "index", str(reference)],
        check=True, capture_output=True, timeout=10,
    )

    def command(r1=None):
        args = [str(ROOT / "bin/bwa"), "mem", "-t", "1", str(reference),
                str(r1 if r1 is not None else ROOT / "data/R1.fastq"),
                str(ROOT / "data/R2.fastq")]
        return shlex.join(args) + " > " + shlex.quote(str(tmp_path / "aligned.sam"))

    return command


@pytest.fixture
def sam_path(alignment_command, tmp_path):
    run_child(alignment_command())
    return tmp_path / "aligned.sam"
