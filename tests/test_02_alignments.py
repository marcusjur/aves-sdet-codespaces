import pysam
import pytest


@pytest.mark.skip(reason="Упражнение 2: удалите этот декоратор и допишите проверки")
def test_reads_are_aligned(sam_path):
    with pysam.AlignmentFile(str(sam_path), "r") as sam:
        reads = list(sam.fetch(until_eof=True))

    assert None  # Восемь записей.
    for read in reads:
        assert None  # Прочтение выровнялось.
