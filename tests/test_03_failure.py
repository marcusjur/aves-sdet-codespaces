import pytest

from AODDB import run_child


@pytest.mark.skip(reason="Упражнение 3: удалите этот декоратор и допишите команду")
def test_missing_fastq(alignment_command, tmp_path):
    cmd = ...  # alignment_command(r1=...)
    with pytest.raises(RuntimeError):
        run_child(cmd)
