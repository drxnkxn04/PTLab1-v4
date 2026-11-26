import subprocess
import sys
from pathlib import Path

import pytest

from src.main import get_path_from_arguments

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEBT_LINE = 'Количество студентов с академическими задолженностями: '


@pytest.fixture()
def correct_arguments_string() -> tuple[list[str], str]:
    return ["-p", "/home/user/file.txt"], "/home/user/file.txt"


@pytest.fixture()
def noncorrect_arguments_string() -> list[str]:
    return ["/home/user/file.txt"]


def test_get_path_from_correct_arguments(
        correct_arguments_string: tuple[list[str], str]) -> None:
    path = get_path_from_arguments(correct_arguments_string[0])
    assert path == correct_arguments_string[1]


def test_get_path_from_noncorrect_arguments(
        noncorrect_arguments_string: list[str]) -> None:
    with pytest.raises(SystemExit) as error:
        get_path_from_arguments(noncorrect_arguments_string[0])
    assert error.value.code == 2


def run_cli(path: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, '-X', 'utf8', 'src/main.py', '-p', str(path)],
        cwd=PROJECT_ROOT, capture_output=True, encoding='utf-8',
    )


@pytest.mark.parametrize(('filename', 'expected'), [
    ('data.json', 2),
    ('data.txt', 0),
])
def test_main_outputs_debt_count(filename, expected):
    result = run_cli(PROJECT_ROOT / 'data' / filename)

    assert result.returncode == 0, result.stderr
    assert 'Rating:' in result.stdout
    assert result.stdout.splitlines()[-1] == f'{DEBT_LINE}{expected}'


def test_main_handles_student_without_grades(tmp_path):
    path = tmp_path / 'students.JSON'
    path.write_text('{"Анна": {}}', encoding='utf-8')

    result = run_cli(path)

    assert result.returncode == 0, result.stderr
    assert result.stdout.splitlines()[-1] == f'{DEBT_LINE}0'


def test_main_reports_invalid_json(tmp_path):
    path = tmp_path / 'invalid.json'
    path.write_text('{', encoding='utf-8')

    result = run_cli(path)

    assert result.returncode != 0
    assert 'Ошибка чтения данных:' in result.stderr
