from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from AODDB import run_child


@pytest.fixture
def process_result(monkeypatch):
    result = SimpleNamespace(returncode=0, stdout="synthetic SAM output", stderr="")
    monkeypatch.setattr("AODDB.subprocess.run", Mock(return_value=result))
    return result


@pytest.mark.skip(reason="Упражнение 4: удалите этот декоратор и допишите проверку")
def test_success(process_result):
    stdout = run_child("bwa mem ref.fa R1.fastq R2.fastq")
    assert None  # Функция вернула stdout процесса.


@pytest.mark.skip(reason="Упражнение 4: удалите этот декоратор и настройте ошибку")
def test_failure(process_result):
    pytest.fail("Задайте returncode и stderr, затем проверьте исключение и его текст")
